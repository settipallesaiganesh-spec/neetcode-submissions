
class Solution:
    def getMaximumGold(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(r, c):
            if (r < 0 or r >= ROWS or
                c < 0 or c >= COLS or grid[r][c] == 0):
                return 0

            gold = grid[r][c]
            grid[r][c] = 0

            max_gold = 0

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                max_gold = max(max_gold, dfs(nr, nc))

            grid[r][c] = gold

            return gold + max_gold

        result = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] > 0:
                    result = max(result, dfs(r, c))

        return result
        #time and space is O(k* 3^k) and O(k ) respectively
