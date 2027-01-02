
class Solution:
    def mostProfitablePath(self, edges: List[List[int]], bob: int, amount: List[int]) -> int:
        n = len(amount)

        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        # Find parent and depth of every node
        parent = [-1] * n
        depth = [0] * n

        stack = [0]
        parent[0] = 0

        while stack:
            node = stack.pop()

            for nei in adj[node]:
                if parent[nei] == -1:
                    parent[nei] = node
                    depth[nei] = depth[node] + 1
                    stack.append(nei)

        # Calculate Bob's arrival time
        bob_time = [float('inf')] * n

        node = bob
        time = 0

        while node != 0:
            bob_time[node] = time
            node = parent[node]
            time += 1

        bob_time[0] = time

        # DFS to calculate Alice's maximum income
        result = float('-inf')

        def dfs(node, par, time, income):
            nonlocal result

            if time < bob_time[node]:
                income += amount[node]
            elif time == bob_time[node]:
                income += amount[node] // 2

            # Alice must reach a leaf
            if len(adj[node]) == 1 and node != 0:
                result = max(result, income)
                return

            for nei in adj[node]:
                if nei != par:
                    dfs(nei, node, time + 1, income)

        dfs(0, -1, 0, 0)

        return result
        #time and space is O(n) and O(n) respectively