
class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)

        if total % k != 0:
            return False

        target = total // k

        nums.sort(reverse=True)

        if nums[0] > target:
            return False

        used = [False] * len(nums)

        def backtrack(start, curr_sum, count):
            if count == k - 1:
                return True

            if curr_sum == target:
                return backtrack(0, 0, count + 1)

            prev = -1

            for i in range(start, len(nums)):
                if used[i] or nums[i] == prev:
                    continue

                if curr_sum + nums[i] > target:
                    continue

                used[i] = True

                if backtrack(i + 1, curr_sum + nums[i], count):
                    return True

                used[i] = False
                prev = nums[i]

                # Avoid exploring equivalent empty subsets
                if curr_sum == 0:
                    break

            return False

        return backtrack(0, 0, 0)
        #time and space is O(k* 2^n) and O(n) respectively
