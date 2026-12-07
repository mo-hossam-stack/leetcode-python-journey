# Problem: 2086. Minimum Number of Food Buckets to Feed the Hamsters
# LeetCode: https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
# Difficulty: Medium
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if 'HHH' in f'H{hamsters}H':
            return -1
        return hamsters.count('H') - hamsters.count('H.H')
