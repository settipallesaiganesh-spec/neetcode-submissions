
class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        n = len(nums)

        dp = [{} for _ in range(n)]
        result = 0

        for i in range(n):
            for j in range(i):
                diff = nums[i] - nums[j]

                # Number of arithmetic subsequences ending at j
                # with the same difference
                count = dp[j].get(diff, 0)

                # Add existing sequences extended by nums[i]
                result += count

                # Store sequences ending at i
                # Include the new pair (nums[j], nums[i])
                dp[i][diff] = dp[i].get(diff, 0) + count + 1

        return result
        #time and space is O(n^2) and O(n^2) respectively
