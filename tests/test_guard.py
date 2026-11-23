"""Tests of the tutor's keys/ guard, tutor/.claude/hooks/keys_guard.py.

Each case writes a hook input as JSON on the script's stdin, the way Claude Code does, and checks the
exit code: 2 blocks the call, 0 lets it run. None of them calls Claude.
"""

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "tutor" / ".claude" / "hooks" / "keys_guard.py"
SETTINGS = ROOT / "tutor" / ".claude" / "settings.json"
WORKSPACE = "/work/ws"


def run(payload, project_dir=WORKSPACE, raw=None):
    """Run the guard on one hook input; return its exit code and its stderr."""
    env = dict(os.environ)
    env["CLAUDE_PROJECT_DIR"] = project_dir
    text = raw if raw is not None else json.dumps(payload)
    done = subprocess.run(
        [sys.executable, "-I", str(SCRIPT)], input=text, capture_output=True, text=True, env=env, timeout=30
    )
    return done.returncode, done.stderr


def call(tool, agent=None, **tool_input):
    payload = {"tool_name": tool, "tool_input": tool_input, "cwd": WORKSPACE}
    if agent:
        payload["agent_type"] = agent
        payload["agent_id"] = "a1"
    return payload


class GuardCase(unittest.TestCase):
    def blocked(self, payload, msg=""):
        code, err = run(payload)
        self.assertEqual(code, 2, msg or json.dumps(payload))
        self.assertTrue(err.strip(), "a block must say why on stderr")

    def allowed(self, payload, msg=""):
        code, err = run(payload)
        self.assertEqual(code, 0, (msg or json.dumps(payload)) + " " + err)


class MainConversationBlocked(GuardCase):
    def test_read(self):
        self.blocked(call("Read", file_path="keys/0001.json"))

    def test_read_ways_of_writing_the_path(self):
        for path in [
            "./keys/0001.json",
            "keys\\0001.json",
            "keys",
            "KEYS/0001.json",
            "Keys/0001.json",
            "lessons/../keys/0001.json",
            WORKSPACE + "/keys/0001.json",
            "C:\\work\\ws\\keys\\0001.json",
            "../ws/keys/0001.json",
            "k*/0001.json",
            "ke?s/0001.json",
        ]:
            with self.subTest(path=path):
                self.blocked(call("Read", file_path=path))

    def test_read_from_a_subfolder_of_the_workspace(self):
        payload = {"tool_name": "Read", "tool_input": {"file_path": "../keys/0001.json"}, "cwd": WORKSPACE + "/lessons"}
        self.blocked(payload)

    def test_grep(self):
        self.blocked(call("Grep", pattern="answer", path="keys"))
        self.blocked(call("Grep", pattern="answer", path="keys/0001.json"))
        self.blocked(call("Grep", pattern="answer", path="lessons", glob="keys/*.json"))
        self.blocked(call("Grep", pattern="answer", path="./KEYS"))

    def test_grep_that_walks_the_workspace(self):
        self.blocked(call("Grep", pattern="answer"))
        self.blocked(call("Grep", pattern="answer", path="."))
        self.blocked(call("Grep", pattern="answer", path=WORKSPACE))
        self.blocked(call("Grep", pattern="answer", path=".", glob="*.json"))
        self.blocked(call("Grep", pattern="answer", path=".", glob="**/*.json"))

    def test_glob(self):
        self.blocked(call("Glob", pattern="keys/*.json"))
        self.blocked(call("Glob", pattern="**/keys/*"))
        self.blocked(call("Glob", pattern="*.json", path="keys"))
        self.blocked(call("Glob", pattern="ke*/*.json"))
        self.blocked(call("Glob", pattern="{keys,quizzes}/*.json"))

    def test_bash(self):
        for command in [
            "cat keys/0001.json",
            "cat ./keys/0001.json",
            "cat " + WORKSPACE + "/keys/0001.json",
            "cat KEYS/0001.json",
            "cat 'ke''ys'/0001.json",
            "cat ke\\ys/0001.json",
            "cat k*/0001.json",
            "cat */0001.json",
            "cat ke?s/0001.json",
            "head -n 5 keys/*.json",
            "ls keys",
            "cd keys && cat 0001.json",
            "grep -r answer .",
            "grep -rn answer lessons ..",
            "grep --recursive answer .",
            "grep -d recurse answer .",
            "rg answer",
            "find . -name '*.json' -exec cat {} +",
            "ls | xargs cat",
        ]:
            with self.subTest(command=command):
                self.blocked(call("Bash", command=command))

    def test_powershell(self):
        for command in [
            "Get-Content keys/0001.json",
            "Get-Content keys\\0001.json",
            "gc .\\Keys\\0001.json",
            "type keys\\0001.json",
            "Select-String answer keys\\*.json",
            "Get-ChildItem -Recurse | Select-String answer",
            "gci -r | Get-Content",
            "Get-Content (Get-Item `k`e`ys\\0001.json)",
        ]:
            with self.subTest(command=command):
                self.blocked(call("PowerShell", command=command))


class OtherSubagentsBlocked(GuardCase):
    def test_a_subagent_that_is_not_named_is_blocked_like_the_main_conversation(self):
        for agent in ["lesson-planner", "general-purpose", "Grader", "grader-2", ""]:
            with self.subTest(agent=agent):
                payload = call("Read", file_path="keys/0001.json")
                payload["agent_type"] = agent
                self.blocked(payload)

    def test_an_agent_id_alone_does_not_open_the_keys(self):
        payload = call("Read", file_path="keys/0001.json")
        payload["agent_id"] = "a1"
        self.blocked(payload)


class AllowedAgents(GuardCase):
    AGENTS = ["grader", "grade-reviewer", "quiz-reviewer", "quiz-writer"]

    def test_each_allowed_agent_reads_keys_with_every_tool(self):
        for agent in self.AGENTS:
            for payload in [
                call("Read", agent, file_path="keys/0001.json"),
                call("Grep", agent, pattern="answer", path="keys"),
                call("Glob", agent, pattern="keys/*.json"),
                call("Bash", agent, command="cat keys/0001.json"),
                call("PowerShell", agent, command="Get-Content keys/0001.json"),
            ]:
                with self.subTest(agent=agent, tool=payload["tool_name"]):
                    self.allowed(payload)


class ReadsThatMustStillWork(GuardCase):
    def test_file_tools(self):
        self.allowed(call("Read", file_path="quizzes/0001.json"))
        self.allowed(call("Read", file_path="MISSION.md"))
        self.allowed(call("Read", file_path=WORKSPACE + "/lessons/0001-context.html"))
        self.allowed(call("Read", file_path="lessons/hotkeys.html"))
        self.allowed(call("Read", file_path="monkeys/keystone.md"))
        self.allowed(call("Glob", pattern="lessons/*.html"))
        self.allowed(call("Glob", pattern="**/*.html"))
        self.allowed(call("Glob", pattern="*", path="quizzes"))
        self.allowed(call("Grep", pattern="answer", path="lessons"))
        self.allowed(call("Grep", pattern="answer", path=WORKSPACE + "/submissions"))
        self.allowed(call("Grep", pattern="answer", path=".", glob="lessons/*.html"))
        self.allowed(call("Grep", pattern="keys", path="lessons"))

    def test_shell(self):
        for tool, command in [
            ("Bash", "ls lessons"),
            ("Bash", "cat quizzes/0001.json"),
            ("Bash", "head -n 20 MISSION.md"),
            ("Bash", "grep answer lessons/0001-context.html"),
            ("Bash", "grep -n practice lessons/*.html"),
            ("Bash", "cat ./lessons/0001.html && ls quizzes"),
            ("Bash", "python .claude/scripts/wordcount.py drafts/0001-context.html 30"),
            ("PowerShell", "Get-Content quizzes/0001.json"),
            ("PowerShell", "Get-ChildItem lessons"),
            ("PowerShell", "python .claude/scripts/wordcount.py drafts/0001-context.html 30"),
        ]:
            with self.subTest(tool=tool, command=command):
                self.allowed(call(tool, command=command))

    def test_tools_the_guard_does_not_cover(self):
        self.allowed(call("Write", file_path="quizzes/0002.json", content="{}"))
        self.allowed(call("WebSearch", query="context windows"))
        self.allowed(call("Agent", subagent_type="lesson-planner", prompt="plan"))


class UnreadableInput(GuardCase):
    def test_input_the_guard_cannot_read_is_blocked(self):
        for raw in ["", "not json", "[]", "null", '"Read"', "{"]:
            with self.subTest(raw=raw):
                code, err = run(None, raw=raw)
                self.assertEqual(code, 2)
                self.assertTrue(err.strip())

    def test_a_guarded_call_with_no_readable_arguments_is_blocked(self):
        self.blocked({"tool_name": "Read"})
        self.blocked({"tool_name": "Bash", "tool_input": {"command": 5}})
        self.blocked({"tool_name": "Grep", "tool_input": "keys"})


class Registration(unittest.TestCase):
    """The hook is wired in tutor/.claude/settings.json the way the bench will run it."""

    def setUp(self):
        self.settings = json.loads(SETTINGS.read_text(encoding="utf-8"))

    def test_the_script_exists(self):
        self.assertTrue(SCRIPT.is_file())

    def test_a_pretooluse_hook_covers_the_five_tools_and_blocks_on_failure(self):
        entries = self.settings["hooks"]["PreToolUse"]
        self.assertEqual(len(entries), 1)
        entry = entries[0]
        self.assertEqual(set(entry["matcher"].split("|")), {"Read", "Grep", "Glob", "Bash", "PowerShell"})
        hook = entry["hooks"][0]
        self.assertEqual(hook["type"], "command")
        self.assertIn("$CLAUDE_PROJECT_DIR/.claude/hooks/keys_guard.py", hook["command"])
        self.assertEqual(hook.get("onFailure"), "block")

    def test_no_deny_rule_hides_keys_from_the_grader(self):
        for rule in self.settings["permissions"].get("deny", []):
            self.assertNotIn("keys", rule.lower())


if __name__ == "__main__":
    unittest.main()
