
class Solution:
    def numWays(self, steps: int, arrLen: int) -> int:
        MOD = 10**9 + 7

        max_pos = min(arrLen, steps // 2 + 1)

        dp = [0] * max_pos
        dp[0] = 1

        for _ in range(steps):
            next_dp = [0] * max_pos

            for j in range(max_pos):
                # Stay
                next_dp[j] = dp[j]

                # Move left
                if j > 0:
                    next_dp[j] += dp[j - 1]

                # Move right
                if j + 1 < max_pos:
                    next_dp[j] += dp[j + 1]

                next_dp[j] %= MOD

            dp = next_dp

        return dp[0]
        #time and space is O(steps*m) and O(m) respectively