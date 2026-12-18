# Problem: 3500. Minimum Cost to Divide Array Into Subarrays
# LeetCode: https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
# Difficulty: Hard
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        N = [0, *accumulate(nums)]
        S = [*accumulate(cost[::-1])][::-1]

        dp = [0] * (n + 1)
        for j in range(1, n + 1):
            dp[j] = min(dp[i] + (N[j] - N[i] + k) * S[i] for i in range(j))

        return dp[n]
