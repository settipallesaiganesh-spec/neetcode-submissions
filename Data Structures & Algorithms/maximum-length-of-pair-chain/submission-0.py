class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        # Sort pairs by their ending value
        pairs.sort(key=lambda x: x[1])

        count = 0
        curr_end = float('-inf')

        for left, right in pairs:
            if left > curr_end:
                count += 1
                curr_end = right

        return count
        #time and space is O(n*logn) and O(1) respectively