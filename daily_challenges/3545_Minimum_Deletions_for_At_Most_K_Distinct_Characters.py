# Problem: 3545. Minimum Deletions for At Most K Distinct Characters
# LeetCode: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Difficulty: Easy
from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values(), reverse=True)
        return sum(counts[k:])
