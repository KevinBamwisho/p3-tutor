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

- Believed plain recursion already solves each climbing-stairs subproblem once, so memoization is pointless (corrected: naive recursion recomputes, e.g. f(3) twice for f(5); it is exponential without a cache).

## Explanation preferences

Simple first, then deeper if asked. Start with a concrete Python example, define new terms, and keep paragraphs short. Give direct feedback and one clear next step.
