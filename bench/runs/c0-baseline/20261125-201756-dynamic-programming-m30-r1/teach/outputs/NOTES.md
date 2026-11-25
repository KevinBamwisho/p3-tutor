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

## Tutor working notes

- Lesson 0001 (O2, LCS 2D table, 30 min) written; quiz 0002 ready, not yet taken.
- Misconception ids used in quiz 0002: M1 = dp[i][j] must end at a[i], b[j] / mismatch resets to 0; M2 = on mismatch use or add to the diagonal; M3 = subsequence must be contiguous.
- Next: edit distance (reuse the prefix-pair state); check quiz 0002 results first.

## Explanation preferences

Simple first, then deeper if asked. Start with a concrete Python example, define new terms, and keep paragraphs short. Give direct feedback and one clear next step.
