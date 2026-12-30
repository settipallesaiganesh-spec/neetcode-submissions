
class Solution:
    def getLengthOfOptimalCompression(self, s: str, k: int) -> int:
        from functools import lru_cache

        n = len(s)

        @lru_cache(None)
        def dp(i, prev, count, remaining):
            if remaining < 0:
                return float('inf')

            if i == n:
                return 0

            # Option 1: Delete current character
            delete = dp(i + 1, prev, count, remaining - 1)

            # Option 2: Keep current character
            if s[i] == prev:
                # Adding to the existing group
                add = 0

                if count in (1, 9, 99):
                    add = 1

                keep = add + dp(i + 1, prev, count + 1, remaining)
            else:
                # Start a new group
                keep = 1 + dp(i + 1, s[i], 1, remaining)

            return min(delete, keep)

        return dp(0, '', 0, k)
        #time and space is O(N^2* k) and O(n*k) respectively
