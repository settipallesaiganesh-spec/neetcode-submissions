class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        sorted_arr = sorted(arr)

        count = {}
        chunks = 0

        for a, b in zip(arr, sorted_arr):
            count[a] = count.get(a, 0) + 1
            count[b] = count.get(b, 0) - 1

            if count[a] == 0:
                del count[a]

            if count.get(b, 0) == 0:
                count.pop(b, None)

            if not count:
                chunks += 1

        return chunks
        #time and space is O(n*log n) and O(n) respectively