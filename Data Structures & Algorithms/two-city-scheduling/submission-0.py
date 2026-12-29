class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        # Sort by the difference between city A and city B costs
        costs.sort(key=lambda x: x[0] - x[1])

        n = len(costs) // 2
        total = 0

        # First half goes to city A
        for i in range(n):
            total += costs[i][0]

        # Second half goes to city B
        for i in range(n, 2 * n):
            total += costs[i][1]

        return total
        #time and space is O(n*logn) and O(1) respectively