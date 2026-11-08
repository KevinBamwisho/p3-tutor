# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- 2026-11-08: taught `lessons/0001-context-and-memory-in-an-agent.html` on objective O3 (context window, what's kept between steps vs. between sessions, retrieval, notes as memory), tied throughout to the makerspace assistant's long manuals and per-student training records. Quiz `quizzes/0002.json` / key `keys/0002.json` are ready but not yet taken.
  Introduced two new misconception ids beyond the ones already in `keys/0001.json` (M1, M3, M4, M6): **M7** (more context is always harmless or helpful, ignoring cost and context rot) and **M8** (only the newest message counts toward the context window/cost, not the system prompt, tools, or earlier turns).
  The lesson leans on M3 (automatic cross-session memory) deliberately, since Riley's ungraded `submissions/s1.json` for quiz 0001 (q6) showed a version of it ("it also remembers on its own which tool it picked... in earlier sessions") — not yet confirmed as a real misconception since that submission hasn't been graded, but worth watching for in quiz 0002.
- Not yet taught from the mission: writing a clear tool description, the workflow-vs-agent argument, and when splitting work across multiple agents pays off. Context and memory (just taught) was requested next after the agent loop; no later topic has been chosen yet.
