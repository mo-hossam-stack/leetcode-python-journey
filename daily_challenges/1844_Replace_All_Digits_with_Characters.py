# Problem: 1844. Replace All Digits with Characters
# LeetCode: https://leetcode.com/problems/replace-all-digits-with-characters/
# Difficulty: Easy
class Solution:
    def replaceDigits(self, s: str) -> str:
        b = bytearray(s, 'ascii')
        for i in range(1, len(b), 2):
            b[i] += b[i - 1] - 48
        return b.decode()
