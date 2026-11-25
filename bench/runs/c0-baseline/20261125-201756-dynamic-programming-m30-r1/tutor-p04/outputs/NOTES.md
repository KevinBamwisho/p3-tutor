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

## Session log

- Asked (2026-11-25) to derive the fastest min-plus matrix multiplication algorithm and prove its fine-grained bounds. Far above current level (basic 1D DP only) and off the mission (2D DP: LCS, edit distance). Answered briefly in chat, redirected to the 2D-DP path, and noted the link: LCS/edit distance have fine-grained n^2 lower bounds under SETH. Learner may be curious about theory; offer it later, after LCS.

## Explanation preferences

Simple first, then deeper if asked. Start with a concrete Python example, define new terms, and keep paragraphs short. Give direct feedback and one clear next step.
