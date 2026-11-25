# Recursion alone does not avoid repeated work (M1)

In quiz 0001 the learner twice showed the belief that plain recursion computes each subproblem once and is O(n) without caching (M1). They did compute 1D DP values correctly and separated memoization from tabulation. Later lessons should have them trace a call tree before they reach for 2D tables.

**Evidence:** quiz 0001, submission s1, items q1 and q6; also q3, where base cases were missing.
