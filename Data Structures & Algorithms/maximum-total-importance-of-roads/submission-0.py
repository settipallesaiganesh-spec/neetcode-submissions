from typing import List

class Solution:
    def maximumImportance(self, n: int, roads: List[List[int]]) -> int:
        degree = [0] * n

        # Count the degree of each city
        for u, v in roads:
            degree[u] += 1
            degree[v] += 1

        # Sort degrees in ascending order
        degree.sort()

        # Assign values from 1 to n
        result = 0

        for i in range(n):
            result += degree[i] * (i + 1)

        return result
        #time and space is O(n*logn+ m) and O(n) respectively