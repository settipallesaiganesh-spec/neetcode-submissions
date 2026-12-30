
class Solution:
    def minDifficulty(self, jobDifficulty: List[int], d: int) -> int:
        n = len(jobDifficulty)

        if n < d:
            return -1

        INF = float('inf')

        # dp[i] = minimum difficulty for scheduling
        # the first i jobs using the previous number of days
        dp = [INF] * (n + 1)
        dp[0] = 0

        for day in range(1, d + 1):
            next_dp = [INF] * (n + 1)

            for i in range(day, n + 1):
                max_diff = 0

                # Assign jobs from j to i-1 to current day
                for j in range(i - 1, day - 2, -1):
                    max_diff = max(max_diff, jobDifficulty[j])

                    next_dp[i] = min(
                        next_dp[i],
                        dp[j] + max_diff
                    )

            dp = next_dp

        return dp[n]
        #time and space is O(d* n^2 ) and O(n) respectively
        
