
class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        n = len(blocks)

        # Count white blocks in the first window
        white = blocks[:k].count('W')
        ans = white

        # Slide the window
        for i in range(k, n):
            if blocks[i - k] == 'W':
                white -= 1

            if blocks[i] == 'W':
                white += 1

            ans = min(ans, white)

        return ans
        #time and space is O(n) and O(1) respectively
