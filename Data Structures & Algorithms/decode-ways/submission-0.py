
class Solution:
    def numDecodings(self, s: str) -> int:
        dp = {}

        def dfs(i):
            if i == len(s):
                return 1

            if s[i] == "0":
                return 0

            if i in dp:
                return dp[i]

            # Decode one digit
            ways = dfs(i + 1)

            # Decode two digits
            if i + 1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
                ways += dfs(i + 2)

            dp[i] = ways
            return ways

        return dfs(0)
        #time and space is O(N) and O(n) respectively
