
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []

        def backtrack(i, total):
            if total == target:
                result.append(subset.copy())
                return

            if i >= len(nums) or total > target:
                return

            # Include current number (can reuse it)
            subset.append(nums[i])
            backtrack(i, total + nums[i])

            # Exclude current number
            subset.pop()
            backtrack(i + 1, total)

        backtrack(0, 0)
        return result
        #Time and space is O(2^(t/m)) and O(t/m) respectively