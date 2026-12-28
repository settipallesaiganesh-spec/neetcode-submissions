
class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        flips = 0
        ones = 0

        for ch in s:
            if ch == '1':
                ones += 1
            else:
                flips = min(flips + 1, ones)

        return flips
        #time and space is O(n) and O(1) respectively
