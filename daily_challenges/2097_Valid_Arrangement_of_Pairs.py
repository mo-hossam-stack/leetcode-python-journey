# Problem: 2097. Valid Arrangement of Pairs
# LeetCode: https://leetcode.com/problems/valid-arrangement-of-pairs/
# Difficulty: Hard
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        into = defaultdict(list) 
        for a, b in pairs:
            into[b].append(a)

        exits = Counter(map(itemgetter(0), pairs))
        last = next((b for b in into if len(into[b]) > exits[b]), pairs[0][1])  
        ans, stack = [], [last]
        while stack:
            if starts := into[stack[-1]]:
                stack.append(starts.pop())
            else:
                a = stack.pop()
                if stack:
                    ans.append((a, stack[-1]))

        return ans
