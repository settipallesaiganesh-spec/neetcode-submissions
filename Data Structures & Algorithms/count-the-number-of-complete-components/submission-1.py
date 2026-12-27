from typing import List

class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = set()
        result = 0

        def dfs(node, component):
            visited.add(node)
            component.append(node)

            for nei in adj[node]:
                if nei not in visited:
                    dfs(nei, component)

        for i in range(n):
            if i not in visited:
                component = []
                dfs(i, component)

                k = len(component)

                if all(len(adj[node]) == k - 1 for node in component):
                    result += 1

        return result
        #time and space is O(V+E) and O(V+E ) respectively