class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        if k == 0:
            return 0

        count = {
            'a': s.count('a'),
            'b': s.count('b'),
            'c': s.count('c')
        }

        if min(count.values()) < k:
            return -1

        left = 0
        max_window = 0

        for right in range(len(s)):
            count[s[right]] -= 1

            while min(count.values()) < k:
                count[s[left]] += 1
                left += 1

            max_window = max(max_window, right - left + 1)

        return len(s) - max_window
        #time and space is O(n) and O(1) respectively