from typing import List

class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        prefix_sum = 0
        result = 0

        for i in range(len(nums)):
            prefix_sum += nums[i]

            # Minimum possible maximum for this prefix
            result = max(result, (prefix_sum + i) // (i + 1))

        return result
        #time and space is O(N) and O(1) respectively