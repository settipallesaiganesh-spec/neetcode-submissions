
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left = 1
        right = max(piles)

        result = right

        while left <= right:
            mid = (left + right) // 2

            # Calculate total hours needed
            hours = 0

            for pile in piles:
                hours += (pile + mid - 1) // mid

            # Check if Koko can finish within h hours
            if hours <= h:
                result = mid
                right = mid - 1
            else:
                left = mid + 1

        return result
        #time and space is O(n*logm ) and O(1) respectively