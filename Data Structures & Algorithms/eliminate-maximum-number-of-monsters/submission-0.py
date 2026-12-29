class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        n = len(dist)

        # Calculate the time required for each monster to arrive
        arrival = [(dist[i] + speed[i] - 1) // speed[i] for i in range(n)]

        # Sort arrival times
        arrival.sort()

        # Eliminate one monster at each minute
        for i in range(n):
            if arrival[i] <= i:
                return i

        return n
        #time and space is O(N*logn) and O(n) respectively