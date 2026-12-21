
class Solution:
    def findMin(self, nums: List[int]) -> int:

        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            # Check which half contains the minimum
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]
        #time and space is O(logn) and O(1) respectively
