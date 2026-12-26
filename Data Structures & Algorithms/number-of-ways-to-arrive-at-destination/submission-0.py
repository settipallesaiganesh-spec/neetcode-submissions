import heapq
from typing import List

class Solution:
    def countPaths(self, n: int, roads: List[List[int]]) -> int:
        MOD = 10**9 + 7

        # Build adjacency list
        adj = [[] for _ in range(n)]

        for u, v, time in roads:
            adj[u].append((v, time))
            adj[v].append((u, time))

        # Initialize distances and path counts
        dist = [float('inf')] * n
        ways = [0] * n

        dist[0] = 0
        ways[0] = 1

        # Min heap: (distance, node)
        heap = [(0, 0)]

        while heap:
            d, node = heapq.heappop(heap)

            if d > dist[node]:
                continue

            for nei, weight in adj[node]:
                new_dist = d + weight

                if new_dist < dist[nei]:
                    dist[nei] = new_dist
                    ways[nei] = ways[node]

                    heapq.heappush(heap, (new_dist, nei))

                elif new_dist == dist[nei]:
                    ways[nei] = (ways[nei] + ways[node]) % MOD

        return ways[n - 1] % MOD
        #time and space is O((V+E)) log V) and O(V+E ) respectively