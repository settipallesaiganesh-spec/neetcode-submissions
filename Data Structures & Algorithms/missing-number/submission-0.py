class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        result = n

        for i in range(n):
            result ^= i ^ nums[i]

        return result
        #time and space is O(n) and O(1) respectively