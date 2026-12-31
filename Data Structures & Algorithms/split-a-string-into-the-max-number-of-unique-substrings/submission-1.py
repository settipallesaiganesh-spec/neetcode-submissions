
class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        used = set()

        def backtrack(index):
            if index == len(s):
                return 0

            ans = 0

            for i in range(index + 1, len(s) + 1):
                sub = s[index:i]

                if sub not in used:
                    used.add(sub)

                    ans = max(ans, 1 + backtrack(i))

                    used.remove(sub)

            return ans

        return backtrack(0)
        #time and space is O(2^n* n) and O(n^2) respectively