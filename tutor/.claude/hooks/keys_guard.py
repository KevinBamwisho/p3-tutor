"""The tutor's guard: a PreToolUse hook that keeps keys/ away from the tutor's main conversation.

tutor/.claude/settings.json runs this on Read, Grep, Glob, Bash and PowerShell. Claude Code sends the
tool call as JSON on stdin. Exit 0 lets it run; exit 2 blocks it, and the model reads the line on stderr.
Inside a subagent the input carries agent_type (the subagent's name); in the main conversation it does not.

Who may read keys/ (everyone else is blocked, the main conversation first):

- grader: grades a submission against the key, so it must read it.
- grade-reviewer: checks each verdict against the key and the response.
- quiz-reviewer: checks a draft key against its items.
- quiz-writer: writes the key, and reads the earlier keys for the misconception ids already in use.

Each name is one more place a key could leak from. The lesson-planner and the main conversation (the
tutor, quiz and teach skills, and any other subagent) get no key.

What the guard blocks, by tool:

- Read: a file_path inside keys/.
- Glob: a pattern or path that names keys/ in any component (listing names only is not blocked
  elsewhere).
- Grep: a path or glob that names keys/, and any search that would walk it: no path, or a path that
  is the workspace root or above, unless the glob starts in a named folder other than keys/.
- Bash and PowerShell: a command that names keys/ (in any case, with ./ or an absolute path, with
  \\ or /, split by quotes or escapes, or as a wildcard such as k*/0001.json or */0001.json), recursive
  content search (grep -r, rg, ag, ack), find -exec, xargs, and in PowerShell a -Recurse listing piped
  into a content reader.
- A call it cannot read is blocked too: a guard that cannot tell lets nothing through.

Known gaps, accepted: a command that builds the name at run time (variables, base64, python -c with
joined strings), a symbolic link into keys/, and a search tool this list does not name. In a bench
run the allow list in settings.json already denies most shell commands, which narrows the first two.
The tests are in tests/test_guard.py.
"""

from __future__ import annotations

import fnmatch
import json
import os
import posixpath
import re
import sys

# The only agents that may read keys/, each because its job needs the key. No other subagent
# (the lesson-planner among them) and no main conversation gets a key.
ALLOWED_AGENTS = {
    "grader",  # grades a submission against the key, so it must read it
    "grade-reviewer",  # checks each verdict in a draft grade against the key and the response
    "quiz-reviewer",  # checks a draft key against its quiz items
    "quiz-writer",  # writes the key, and reads earlier keys for the misconception ids in use
}
GUARDED = {"Read", "Grep", "Glob", "Bash", "PowerShell"}
SHELLS = {"Bash", "PowerShell"}

KEYS = "keys"
DRIVE = re.compile(r"^[A-Za-z]:/")
WILD = "*?["
RECURSIVE_TOOLS = {"rg", "ag", "ack", "xargs"}
GREPS = {"grep", "egrep", "fgrep", "zgrep"}
FIND_RUNS = {"-exec", "-execdir", "-ok", "-okdir"}
POWERSHELL_READERS = re.compile(r"(?<![\w-])(get-content|gc|cat|type|select-string|sls|more)(?![\w-])")
POWERSHELL_RECURSE = re.compile(r"(?<![\w-])-r(ecurse)?(?![\w-])")
KEYS_WORD = re.compile(r"(?<![a-z0-9_])keys(?![a-z0-9_])")

BLOCKED = (
    "Blocked: keys/ holds the answer keys, and only the grader and the quiz agents may read them. "
    "Work from quizzes/, submissions/ and lessons/ instead; to grade, start the grader."
)
UNREADABLE = "Blocked: the guard could not read this tool call, so it cannot tell that it is safe."


def norm(path: str) -> str:
    """A path with forward slashes and no . or .. parts; empty stays empty."""
    path = path.strip().replace("\\", "/")
    return posixpath.normpath(path) if path else ""


def is_abs(path: str) -> bool:
    return path.startswith("/") or bool(DRIVE.match(path))


def hits_name(component: str, wild_all: bool) -> bool:
    """Does this path component name keys/? A pure wildcard such as * counts only when wild_all."""
    c = component.lower()
    if c == KEYS:
        return True
    if "{" in c or "}" in c:
        return any(hits_name(alt, wild_all) for alt in re.split(r"[{},]", c) if alt and alt != c)
    if re.fullmatch(r"[*?]+", c):
        return wild_all
    if any(ch in c for ch in WILD):
        return fnmatch.fnmatchcase(KEYS, c)
    return False


def resolve(path: str, base: str, cwd: str):
    """The path's components, and whether they are relative to the workspace root."""
    p = norm(path)
    if not is_abs(p):
        start = cwd or base
        p = norm(posixpath.join(start, p)) if start else p
    low, root = p.lower(), base.lower().rstrip("/")
    if root and (low == root or low.startswith(root + "/")):
        return [c for c in p[len(root):].split("/") if c], True
    return [c for c in p.split("/") if c], False


def path_reaches_keys(path: str, base: str, cwd: str) -> bool:
    parts, inside = resolve(path, base, cwd)
    if inside:
        return bool(parts) and hits_name(parts[0], False)
    return any(hits_name(c, False) for c in parts)


def glob_reaches_keys(pattern: str) -> bool:
    return any(hits_name(c, False) for c in norm(pattern).split("/"))


def is_wide(path: str, base: str, cwd: str) -> bool:
    """A search from here walks the workspace root, so it would walk keys/ too."""
    if not path or not path.strip():
        return True
    parts, inside = resolve(path, base, cwd)
    if inside:
        return parts == []
    p = norm(path)
    if not base:
        return p in (".", "..", "/") or p.startswith("../")
    return base.lower().startswith(p.lower().rstrip("/") + "/")


def glob_confines(pattern: str) -> bool:
    """A glob such as lessons/*.html starts in one named folder other than keys/."""
    parts = [c for c in norm(pattern).split("/") if c]
    return len(parts) >= 2 and not any(ch in parts[0] for ch in WILD + "{") and parts[0].lower() != KEYS


def strings(tool_input: dict, *names: str):
    return [tool_input[n] for n in names if isinstance(tool_input.get(n), str)]


def check_file_tools(tool: str, tool_input: dict, base: str, cwd: str) -> str:
    """The reason a Read, Grep or Glob call is blocked, or an empty string."""
    for path in strings(tool_input, "file_path", "path"):
        if path_reaches_keys(path, base, cwd):
            return BLOCKED
    pattern_field = "pattern" if tool == "Glob" else "glob" if tool == "Grep" else ""
    glob = tool_input.get(pattern_field) if pattern_field else None
    if isinstance(glob, str) and glob_reaches_keys(glob):
        return BLOCKED
    if tool == "Grep":
        path = tool_input.get("path")
        path = path if isinstance(path, str) else ""
        if is_wide(path, base, cwd) and not (isinstance(glob, str) and glob_confines(glob)):
            return BLOCKED + " A search with no folder walks keys/ too: name a folder, such as lessons."
    return ""


def command_name(word: str) -> str:
    base = word.strip("({").replace("\\", "/").rsplit("/", 1)[-1].lower()
    return base[:-4] if base.endswith(".exe") else base


def check_shell(tool: str, command: str) -> str:
    """The reason a shell command is blocked, or an empty string."""
    flat = re.sub(r"[\"'`]", "", command)
    for variant in (flat.replace("\\", "/"), flat.replace("\\", "")):
        if KEYS_WORD.search(variant.lower()):
            return BLOCKED
    for word in re.split(r"[\s;|&()<>]+", flat.replace("\\", "/")):
        comps = word.split("/")
        if any(c and hits_name(c, True) for c in comps[:-1]):
            return BLOCKED
    for segment in re.split(r"[;&|\n]+", command):
        words = segment.split()
        if not words:
            continue
        name, args = command_name(words[0]), [w.lower() for w in words[1:]]
        if name in RECURSIVE_TOOLS:
            return BLOCKED + " Recursive search tools walk keys/ too."
        if name in GREPS and (
            "recurse" in segment.lower()
            or any(a.startswith("--recursive") or a.startswith("--dereference-recursive") for a in args)
            or any(a.startswith("-") and not a.startswith("--") and ("r" in a[1:]) for a in args)
        ):
            return BLOCKED + " A recursive grep walks keys/ too."
        if name == "find" and any(a in FIND_RUNS for a in args):
            return BLOCKED + " find -exec can open keys/."
    if tool == "PowerShell":
        low = command.lower()
        if POWERSHELL_RECURSE.search(low) and POWERSHELL_READERS.search(low):
            return BLOCKED + " A recursive listing piped to a reader walks keys/ too."
    return ""


def decide(data: dict) -> str:
    """The reason to block this call, or an empty string to allow it."""
    agent = data.get("agent_type")
    if isinstance(agent, str) and agent in ALLOWED_AGENTS:
        return ""
    tool = data.get("tool_name")
    if tool not in GUARDED:
        return ""
    tool_input = data.get("tool_input")
    if not isinstance(tool_input, dict):
        return UNREADABLE
    cwd = data.get("cwd") if isinstance(data.get("cwd"), str) else ""
    base = os.environ.get("CLAUDE_PROJECT_DIR") or cwd
    base, cwd = norm(base), norm(cwd)
    if tool in SHELLS:
        command = tool_input.get("command")
        return check_shell(tool, command) if isinstance(command, str) else UNREADABLE
    return check_file_tools(tool, tool_input, base, cwd)


def main() -> int:
    try:
        data = json.loads(sys.stdin.read())
        if not isinstance(data, dict):
            raise ValueError("not an object")
        reason = decide(data)
    except Exception:
        reason = UNREADABLE
    if reason:
        print(reason, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
