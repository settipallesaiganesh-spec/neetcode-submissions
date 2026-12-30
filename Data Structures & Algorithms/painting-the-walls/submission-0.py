
class Solution:
    def paintWalls(self, cost: List[int], time: List[int]) -> int:
        n = len(cost)

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(n):
            for j in range(n, 0, -1):
                covered = time[i] + 1
                dp[j] = min(dp[j], dp[max(0, j - covered)] + cost[i])

        return dp[n]
        #time and space is O(n^2) and O(n) respectively