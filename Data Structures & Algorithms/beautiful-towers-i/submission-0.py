class Solution:
    def maximumSumOfHeights(self, heights: List[int]) -> int:
        n=len(heights)
        ans=0
        for peak in range(n):
            total=heights[peak]
            prev=heights[peak]
            for i in range(peak-1, -1,-1):
                prev = min(prev, heights[i])
                total += prev

            # Build the right side
            prev = heights[peak]
            for i in range(peak + 1, n):
                prev = min(prev, heights[i])
                total += prev

            ans = max(ans, total)

        return ans
        #time and space is O(n^2) and O(1) respectively