from collections import Counter

class Solution:
    def minimumPushes(self, word: str) -> int:
        freq = sorted(Counter(word).values(), reverse=True)

        result = 0

        for i, count in enumerate(freq):
            pushes = (i // 8) + 1
            result += count * pushes

        return result
        #time and space is O(n) and O(1) respectively