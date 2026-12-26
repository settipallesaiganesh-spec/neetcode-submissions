from typing import List

class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:

        def can_cut(intervals):
            intervals.sort()

            groups = 0
            end = -1

            for start, finish in intervals:
                if start >= end:
                    groups += 1

                end = max(end, finish)

            return groups >= 3

        # Check vertical cuts using x-coordinates
        x_intervals = [(x1, x2) for x1, y1, x2, y2 in rectangles]

        # Check horizontal cuts using y-coordinates
        y_intervals = [(y1, y2) for x1, y1, x2, y2 in rectangles]

        return can_cut(x_intervals) or can_cut(y_intervals)
        #time and space is O(m*logm) and O(m) respectively