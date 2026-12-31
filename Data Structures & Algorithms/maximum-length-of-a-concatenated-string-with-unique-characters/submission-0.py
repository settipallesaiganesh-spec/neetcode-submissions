
class Solution:
    def maxLength(self, arr: List[str]) -> int:
        ans = 0

        def backtrack(index, chars):
            nonlocal ans

            ans = max(ans, len(chars))

            for i in range(index, len(arr)):
                word = arr[i]

                # Skip strings containing duplicate characters
                if len(set(word)) != len(word):
                    continue

                # Skip if characters overlap
                if set(word) & chars:
                    continue

                backtrack(i + 1, chars | set(word))

        backtrack(0, set())

        return ans
        #time and  space is O(2^n* L) and O(n*L) respectively
