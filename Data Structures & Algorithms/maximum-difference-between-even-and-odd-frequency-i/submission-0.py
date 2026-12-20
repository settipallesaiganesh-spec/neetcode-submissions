class Solution:
    def maxDifference(self, s: str) -> int:
        freq = {}

        # Count frequency of each character
        for char in s:
            freq[char] = freq.get(char, 0) + 1

        # Find maximum odd frequency and minimum even frequency
        max_odd = 0
        min_even = float('inf')

        for count in freq.values():
            if count % 2 == 1:
                max_odd = max(max_odd, count)
            else:
                min_even = min(min_even, count)

        return max_odd - min_even
        #time and space is O(n) and O(1) respectively