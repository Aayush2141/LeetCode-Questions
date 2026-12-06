# Last updated: 07/12/2026, 02:24:51
1class Solution:
2    def rob(self, nums: list[int]) -> int:
3        n=len(nums)
4
5        if n<=1:
6            return nums[0]
7
8        dp=[0]*n
9        dp[0]=nums[0]
10        dp[1]=max(nums[0],nums[1])
11
12        for i in range(2,n):
13            rob=nums[i]+dp[i-2]
14            skip=dp[i-1]
15
16            dp[i]=max(rob,skip)
17        
18        return dp[n-1]