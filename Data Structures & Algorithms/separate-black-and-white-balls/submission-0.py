class Solution:
    def minimumSteps(self, s: str) -> int:
        black = 0
        swaps = 0

        for ch in s:
            if ch == '1':
                black += 1
            else:
                swaps += black

        return swaps
        #time and space is O(n) and O(1 ) respectively