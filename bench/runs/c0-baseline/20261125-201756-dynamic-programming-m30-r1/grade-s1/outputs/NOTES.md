# Notes

## What I already know

- Comfortable reading and writing basic Python.
- Know recursion, memoization, tabulation, and simple 1D dynamic programming such as climbing stairs and house robber.
- Can usually recognize repeated subproblems once someone explains the state.

## What I want to learn

- How to define a useful two-index state for 2D dynamic programming.
- How to choose base cases and transitions for longest common subsequence.
- How to transfer that approach to edit distance without just memorizing a recurrence.

## Where I get stuck

- Deciding what `dp[i][j]` means before writing code.
- Choosing between neighboring states when characters match or do not match.

- Believes plain recursion avoids repeated work / is O(n) without caching (M1; quiz 0001 q1, q6).
- Tends to omit base cases when stating a recurrence (quiz 0001 q3).

## Quiz 0001 result (s1)

Correct: q2, q4, q5. Partial: q3 (no base cases). Wrong: q1, q6 (M1). Next: revisit the call tree and distinct-state counting, then move to O2 (LCS).

## Explanation preferences

Simple first, then deeper if asked. Start with a concrete Python example, define new terms, and keep paragraphs short. Give direct feedback and one clear next step.
