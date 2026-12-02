# Last updated: 02/12/2026, 19:24:26
1class Solution:
2    def lengthOfLIS(self, nums: list[int]) -> int:
3        dp=[1]*len(nums)
4
5        for i in range(len(nums)):
6            for j in range(i):
7                if nums[i]>nums[j]:
8                    dp[i]=max(dp[i],dp[j]+1)
9        
10        return max(dp)