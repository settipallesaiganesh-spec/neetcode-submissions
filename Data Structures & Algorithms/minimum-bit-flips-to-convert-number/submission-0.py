class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        return (start ^ goal).bit_count()
        #time and space is O(log(max(start, goal))) and O(1) respectively