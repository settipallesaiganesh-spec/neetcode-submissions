
class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        def dfs(r, c):
            if (r < 0 or r >= rows or
                c < 0 or c >= cols or
                grid[r][c] == 0):
                return 0

            fish = grid[r][c]
            grid[r][c] = 0

            fish += dfs(r + 1, c)
            fish += dfs(r - 1, c)
            fish += dfs(r, c + 1)
            fish += dfs(r, c - 1)

            return fish

        ans = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] > 0:
                    ans = max(ans, dfs(r, c))

        return ans
        #time and space is O(m*n) and O(m*n) respectively
