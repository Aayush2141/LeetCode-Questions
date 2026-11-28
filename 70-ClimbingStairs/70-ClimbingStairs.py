# Last updated: 29/11/2026, 04:31:49
1class Solution:
2    def climbStairs(self, n: int) -> int:
3        dp=[0]*(n+1)
4
5        dp[0]=1
6        dp[1]=1
7
8        for i in range(2,n+1):
9            dp[i]=dp[i-1]+dp[i-2]
10
11        return dp[n]
12
13
14# class Solution:
15#     def climbStairs(self, n: int) -> int:
16#         dp = [-1] * (n + 1)
17
18#         def solve(i):
19#             # Base cases
20#             if i == 0 or i == 1:
21#                 return 1
22
23#             # Already calculated?
24#             if dp[i] != -1:
25#                 return dp[i]
26
27#             # Calculate and store
28#             dp[i] = solve(i - 1) + solve(i - 2)
29
30#             return dp[i]
31
32#         return solve(n)
33