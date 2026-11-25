# 0001 - First session

## Topic
Basic 1D dynamic programming in Python.

## Objective covered
O1: Define a 1D state, base cases, and recurrence; solve with memoization or tabulation.

## What the learner worked through
- Climbing stairs: `dp[i]` counts ways to reach step `i` with 1-step or 2-step moves.
- Base cases `dp[0] = 1` and `dp[1] = 1`; recurrence `dp[i] = dp[i-1] + dp[i-2]`.
- House robber: `dp[i]` represents the best total from the first `i` houses, deciding whether to skip the current house or take it.
- Memoization caches recursive subproblem answers; tabulation fills states in dependency order.

## Evidence of understanding
The learner can compute a small climbing-stairs table and distinguish top-down memoization from bottom-up tabulation. The learner still needs to explain why base cases matter and to avoid assuming recursion alone removes repeated work.

## Next learning target
O2: Design and trace a 2D table for longest common subsequence. Start by defining the two indices with a small worked example before giving code.

## Teaching preferences
Use short, direct explanations and concrete Python examples. Give practice after the worked example.
