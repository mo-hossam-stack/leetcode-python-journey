# Problem: 2295. Replace Elements in an Array
# LeetCode: https://leetcode.com/problems/replace-elements-in-an-array/
# Difficulty: Medium
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        final = {}
        for old, new in reversed(operations):
            final[old] = final.get(new, new)
        return [final.get(old, old) for old in nums]
