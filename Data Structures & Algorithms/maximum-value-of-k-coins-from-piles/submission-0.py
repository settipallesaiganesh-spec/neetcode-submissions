
from typing import List

class Solution:
    def maxValueOfCoins(self, piles: List[List[int]], k: int) -> int:
        dp = [0] * (k + 1)

        for pile in piles:
            prefix = [0]

            for coin in pile:
                prefix.append(prefix[-1] + coin)

            for i in range(k, 0, -1):
                for take in range(1, min(len(pile), i) + 1):
                    dp[i] = max(
                        dp[i],
                        dp[i - take] + prefix[take]
                    )

        return dp[k]
        #time and space is O(n*k*K) and O(k+m) respectively
