from typing import List
from collections import defaultdict

class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        arr = sorted(nums)

        groups = []
        group = [arr[0]]

        # Create groups based on the difference between adjacent values
        for i in range(1, len(arr)):
            if arr[i] - arr[i - 1] <= limit:
                group.append(arr[i])
            else:
                groups.append(group)
                group = [arr[i]]

        groups.append(group)

        # Map each value to its group
        value_group = {}
        for idx, group in enumerate(groups):
            for num in group:
                value_group[num] = idx

        # Store sorted values for each group
        group_values = defaultdict(list)
        for idx, group in enumerate(groups):
            group_values[idx] = group[:]

        # Reconstruct the lexicographically smallest array
        result = []
        for num in nums:
            idx = value_group[num]
            result.append(group_values[idx].pop(0))

        return result
        #time and space is O(n*logn) and O(n) respectively