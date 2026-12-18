
class Solution:
    def rob(self, nums: List[int]) -> int:

        def rob_linear(arr):
            rob1 = 0
            rob2 = 0

            for num in arr:
                temp = max(rob1 + num, rob2)

                rob1 = rob2
                rob2 = temp

            return rob2

        if len(nums) == 1:
            return nums[0]

        return max(
            rob_linear(nums[:-1]),
            rob_linear(nums[1:])
        )
        #time and space is O(n) and O(n) respectively