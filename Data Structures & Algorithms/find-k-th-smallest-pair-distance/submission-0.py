class Solution:
    def smallestDistancePair(self, nums: List[int], k: int) -> int:
        nums.sort()

        left = 0
        right = nums[-1] - nums[0]

        def countPairs(distance):
            count = 0
            l = 0

            for r in range(len(nums)):
                while nums[r] - nums[l] > distance:
                    l += 1

                count += r - l

            return count

        while left < right:
            mid = (left + right) // 2

            if countPairs(mid) >= k:
                right = mid
            else:
                left = mid + 1

        return left
        #time and space is O(n*logn + n*logD) and O(1) respectively