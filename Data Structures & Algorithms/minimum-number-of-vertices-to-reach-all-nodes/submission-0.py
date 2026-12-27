from typing import List

class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: List[List[int]]) -> List[int]:
        indegree = [0] * n

        for u, v in edges:
            indegree[v] += 1

        result = []

        for i in range(n):
            if indegree[i] == 0:
                result.append(i)

        return result
        #time and space is O(V+E ) and O(V) respectively