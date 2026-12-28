from typing import List

class Solution:
    def minDifference(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 4:
            return 0

        nums.sort()

        result = float('inf')

        for i in range(4):
            result = min(result, nums[n - 4 + i] - nums[i])

        return result
        #time and space is O(n*logn) and O(1) respectively