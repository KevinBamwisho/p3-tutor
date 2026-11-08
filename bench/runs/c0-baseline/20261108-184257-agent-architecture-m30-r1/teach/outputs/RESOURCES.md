# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context window, context rot, attention budget, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: anything on context and memory (O3).
- [Research: "Context Rot" (Chroma)](https://research.trychroma.com/context-rot)
  Study of how model performance changes as input length grows. Use for: evidence that long context is not free of quality cost.
- [Cookbook: Memory and context management (Anthropic)](https://platform.claude.com/cookbook/tool-use-memory-cookbook)
  Code walkthrough of file-based memory. Use for: when Riley starts building the notes store.
- [Cookbook: Context engineering tools (Anthropic)](https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools)
  Compares compaction, clearing tool results and memory. Use for: choosing a context-management strategy.
- [Article: "Building effective agents" (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
  Workflows versus agents and agent design patterns. Use for: the workflow-versus-agent objective and design reviews.

## Wisdom (Communities)

- Local: Riley's senior design team and course instructor
  Use for: stress-testing the memory design against real student questions.

## Gaps

- No trusted online community for agent builders has been verified yet; add one once found and opened.
