
from typing import List
from collections import Counter

class Solution:
    def numWays(self, words: List[str], target: str) -> int:
        MOD = 10**9 + 7

        m = len(words[0])
        n = len(target)

        # Count character frequencies at each column
        freq = [Counter() for _ in range(m)]

        for word in words:
            for i, ch in enumerate(word):
                freq[i][ch] += 1

        # dp[i] = ways to form first i characters of target
        dp = [0] * (n + 1)
        dp[0] = 1

        for col in range(m):
            for i in range(n - 1, -1, -1):
                count = freq[col][target[i]]

                dp[i + 1] = (
                    dp[i + 1] + dp[i] * count
                ) % MOD

        return dp[n]
        #time and space is O(W*M+ m*n) and O(26*m + n) respectively
