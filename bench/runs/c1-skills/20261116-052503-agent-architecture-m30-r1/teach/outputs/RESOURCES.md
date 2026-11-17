# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on context rot, just-in-time retrieval, structured notes and compaction. Use for: anything about what to keep in context and why.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official description of what counts toward the window and how turns accumulate. Use for: token accounting, window sizes, overflow behavior.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How a client-side notes folder works across sessions, with security cautions. Use for: designing saved notes between sessions.

## Wisdom (Communities)

- Local: the team's own design reviews and the university makerspace staff
  Use for: testing where each fact should live against real student questions.

## Gaps

- A trusted, beginner-level source on retrieval scoring (embeddings and search ranking) for long manuals.
