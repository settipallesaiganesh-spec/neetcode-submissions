
class Solution:
    def rob(self, nums: List[int]) -> int:

        rob1 = 0
        rob2 = 0

        for num in nums:
            temp = max(rob1 + num, rob2)

            rob1 = rob2
            rob2 = temp

        return rob2
        #time and space is O(n)and O(1) respectively
