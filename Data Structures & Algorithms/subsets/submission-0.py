
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def backtrack(i):
            if i == len(nums):
                result.append(subset.copy())
                return

            # Include the current element
            subset.append(nums[i])
            backtrack(i + 1)

            # Exclude the current element
            subset.pop()
            backtrack(i + 1)

        backtrack(0)
        return result
        #time and space is O(n* 2^n) and O(n) respectively