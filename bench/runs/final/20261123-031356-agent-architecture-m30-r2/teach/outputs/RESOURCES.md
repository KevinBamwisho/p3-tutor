# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for context as a finite resource, context rot, just-in-time retrieval, structured note-taking and compaction. Use for: what to keep in context, what to save outside it, how an agent finds a page in a long document.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official description of the context window, how turns accumulate, what counts toward it, context rot, compaction and tool result clearing. Use for: exact rules on what is in the window and what it costs.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/en/docs/agents-and-tools/tool-use/memory-tool)
  Official description of a file-based memory tool the application implements itself, with the model reading and writing files in a /memories directory. Use for: how notes persist between sessions.

## Wisdom (Communities)

- None chosen yet. Gap: a community where student teams discuss building LLM agents.

## Gaps

- A beginner-level source on retrieval over long documents (chunking and search) for the manuals use case.
