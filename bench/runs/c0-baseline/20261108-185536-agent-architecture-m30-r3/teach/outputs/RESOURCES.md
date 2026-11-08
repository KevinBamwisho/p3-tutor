# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: deciding what stays in context and what is saved or retrieved.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the window is counted turn by turn, with tool use; model window sizes change, so check it. Use for: what counts toward the window, cost of resending history.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term versus long-term memory, semantic/episodic/procedural memory, when to write memories. Use for: vocabulary and design choices for saving things between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://anthropic.com/research/contextual-retrieval)
  Chunking, embeddings versus keyword (BM25) search, adding context to chunks. Use for: designing manual search.

## Wisdom (Communities)

- Local: makerspace staff and the course instructor
  Use for: real student questions to build a retrieval test set.
