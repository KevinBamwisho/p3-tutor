# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Attention budget, context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: anything about what goes in context and how to keep it small.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, accumulation across turns, compaction, overflow. Use for: exact facts about limits and token counting.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side file memory, commands, multisession pattern, path safety. Use for: designing notes that persist between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://anthropic.com/research/contextual-retrieval)
  Why chunks need context, why to combine embeddings with BM25. Use for: the manual search tool.

## Wisdom (Communities)

- Local: the university makerspace staff and student users
  Use for: collecting real questions and sorting them into manual search, live lookup and notes.

## Gaps

- A trusted, hands-on tutorial on building a small retrieval index in Python for the manuals.
