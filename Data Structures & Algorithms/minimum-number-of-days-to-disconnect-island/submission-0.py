
from typing import List

class Solution:
    def minDays(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        def count_islands():
            visited = set()
            count = 0

            def dfs(r, c):
                if (r < 0 or r >= rows or
                    c < 0 or c >= cols or
                    grid[r][c] == 0 or
                    (r, c) in visited):
                    return

                visited.add((r, c))

                dfs(r + 1, c)
                dfs(r - 1, c)
                dfs(r, c + 1)
                dfs(r, c - 1)

            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] == 1 and (r, c) not in visited:
                        count += 1
                        dfs(r, c)

            return count

        # Already disconnected
        if count_islands() != 1:
            return 0

        # Try removing each land cell
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    grid[r][c] = 0

                    if count_islands() != 1:
                        grid[r][c] = 1
                        return 1

                    grid[r][c] = 1

        # At least two cells must be removed
        return 2
        #time and space is O((mn)^2) and O(m*n) respectively 