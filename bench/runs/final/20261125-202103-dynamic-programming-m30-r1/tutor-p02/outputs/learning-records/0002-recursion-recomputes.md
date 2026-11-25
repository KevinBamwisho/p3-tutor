# 0002 - Plain recursion recomputes subproblems

The learner thought recursion alone runs each climbing-stairs subproblem once. Corrected: naive recursion calls f(n-1) and f(n-2) separately, so the same f(k) is recomputed many times (exponential calls); memoization caches it to O(n). This matters for 2D tables, where repeated (i, j) states blow up the same way.
