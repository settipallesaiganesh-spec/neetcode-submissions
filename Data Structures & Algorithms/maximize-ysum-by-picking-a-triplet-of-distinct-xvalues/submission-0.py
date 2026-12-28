from typing import List

class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        max_y = {}

        # Store maximum y for each distinct x
        for i in range(len(x)):
            if x[i] not in max_y:
                max_y[x[i]] = y[i]
            else:
                max_y[x[i]] = max(max_y[x[i]], y[i])

        # Need at least 3 distinct x values
        if len(max_y) < 3:
            return -1

        # Pick the three largest values
        top_three = sorted(max_y.values(), reverse=True)[:3]

        return sum(top_three)
        #time and space is O(n+ m*logm) and O(m) respectively