# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on what goes into an agent's context, limits of attention, just-in-time retrieval, compaction and note-taking. Use for: context, memory and retrieval decisions (O3).
- [Docs: "Context windows" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official description of what counts toward the window, token accounting across turns, caching and overflow. Use for: exact facts about the context window and its limits.
- [Article: "Effective harnesses for long-running agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
  How an agent keeps its place across many sessions. Use for: designing state that survives between sessions.

## Wisdom (Communities)

- Local: the learner's senior design team and the makerspace staff
  Use for: checking which student facts are worth remembering and which manual pages students actually ask about.

## Gaps

- A trusted, beginner-level source on how retrieval scoring works (matching by meaning), for the lesson after O3.
