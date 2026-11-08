# Agent Architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The primary source for O3. Explains context as a finite, degrading resource ("context rot"), and lays out the two long-horizon techniques that matter for the makerspace assistant: compaction (summarize and restart) and structured note-taking / agentic memory (write to files outside the context window, read back later). Also frames retrieval as a spectrum from embedding-based up-front loading to "just-in-time" tool-based lookup, and says most real agents hybridize the two. Use for: any question about what to keep in context vs. what to fetch or persist.
- [Claude Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official, exact statement of what counts toward a request's context window (system prompt, tool definitions, every message, the output) and how it accumulates turn over turn. Use for: token accounting, why cost grows with conversation length, context window sizes by model.
- [Claude Docs: "Using the Messages API"](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  States plainly that the Messages API is stateless: the caller resends the full conversation every call. Use for: the "between steps" question — what the model holds onto on its own (nothing) versus what the program resends.
- [Claude Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete, buildable version of "notes as memory": an agent reads a `/memories` directory before starting work and writes files there as it learns things, so a later session (a reset context window) can recover state. Includes the "multisession" pattern: a progress log plus a checklist, read at the start of every session and updated at the end. Use for: designing how the makerspace assistant remembers a student's training status between visits.

## Wisdom (Communities)

- [r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/)
  Large, active subreddit for people building with Claude. Use for: real-world trade-offs between context size, retrieval, and persisted memory on a small budget — the kind of judgment call no single doc settles.
