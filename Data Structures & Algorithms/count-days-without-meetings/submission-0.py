from typing import List

class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:

        meetings.sort()

        free_days = 0
        last_end = 0

        for start, end in meetings:

            if start > last_end + 1:
                free_days += start - last_end - 1

            last_end = max(last_end, end)

        # Count free days after the last meeting
        free_days += days - last_end

        return free_days
        #time and space is O(n*logn) and O(1) respectively