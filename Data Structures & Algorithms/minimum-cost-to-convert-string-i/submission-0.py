from typing import List

class Solution:
    def minimumCost(self, source: str, target: str, original: List[str], changed: List[str], cost: List[int]) -> int:
        INF = float('inf')

        # Initialize distance matrix
        dist = [[INF] * 26 for _ in range(26)]

        for i in range(26):
            dist[i][i] = 0

        # Add conversion rules
        for u, v, w in zip(original, changed, cost):
            a = ord(u) - ord('a')
            b = ord(v) - ord('a')

            dist[a][b] = min(dist[a][b], w)

        # Floyd-Warshall algorithm
        for k in range(26):
            for i in range(26):
                for j in range(26):
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

        # Calculate minimum conversion cost
        total = 0

        for s, t in zip(source, target):
            if s == t:
                continue

            a = ord(s) - ord('a')
            b = ord(t) - ord('a')

            if dist[a][b] == INF:
                return -1

            total += dist[a][b]

        return total
        #time and space is O(n+m+ 26^3) and O(1) respectively