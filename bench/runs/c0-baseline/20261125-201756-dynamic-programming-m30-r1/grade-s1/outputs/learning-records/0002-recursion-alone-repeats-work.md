# Misconception to work on: plain recursion already avoids repeated work (M1)

In quiz 0001 the learner chose "plain recursion computes each step once" (q1) and said memoized-free recursion is O(n) (q6). They need to see that the cache, not the recursion, removes repeated subproblems and gives O(n) from the count of distinct states.
They did solve climbing stairs (5 ways) and house robber (12) correctly and told memoization from tabulation (q5), but left the base cases out of their q3 recurrence.

**Evidence:** quiz 0001, submission s1, items q1, q3, q6.
**Implications:** Before the 2D table in O2, revisit the climbing-stairs call tree and count distinct states; ask for base cases whenever the learner gives a recurrence. Counting states (n for 1D, m*n for 2D) links to why 2D DP is efficient.
