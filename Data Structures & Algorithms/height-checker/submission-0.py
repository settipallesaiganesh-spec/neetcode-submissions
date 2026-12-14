
class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected = sorted(heights)

        count = 0

        for i in range(len(heights)):
            if heights[i] != expected[i]:
                count += 1

        return count
        #time and space is o(n*logn) and O(n) respectively