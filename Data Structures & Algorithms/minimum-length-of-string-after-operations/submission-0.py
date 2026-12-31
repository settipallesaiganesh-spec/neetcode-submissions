class Solution:
    def minimumLength(self, s: str) -> int:
        freq = [0] * 26

        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        result = 0

        for count in freq:
            if count == 0:
                continue
            elif count % 2 == 0:
                result += 2
            else:
                result += 1

        return result
        #time and space is O(n) and O(1) respectively