# Problem: 1961. Check If String Is a Prefix of Array
# LeetCode: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
# Difficulty: Easy
class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        i = 0
        for word in words:
            if len(word) > len(s) - i:
                return False

            for ch in word:
                if s[i] != ch:
                    return False
                i += 1

            if i == len(s):
                return True

        return False
