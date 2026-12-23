class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        n = len(grid)
        visited = set()
        queue = deque()

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        # Find the first island
        def dfs(r, c):
            if (r < 0 or r >= n or c < 0 or c >= n):
                return

            if grid[r][c] == 0 or (r, c) in visited:
                return

            visited.add((r, c))
            queue.append((r, c))

            for dr, dc in directions:
                dfs(r + dr, c + dc)

        # Locate any land cell
        found = False

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r, c)
                    found = True
                    break
            if found:
                break

        # BFS to reach the second island
        distance = 0

        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if (nr < 0 or nr >= n or
                        nc < 0 or nc >= n or
                        (nr, nc) in visited):
                        continue

                    if grid[nr][nc] == 1:
                        return distance

                    visited.add((nr, nc))
                    queue.append((nr, nc))

            distance += 1

        return -1
        #time and space is O(n^2) and O(n^2) respectively