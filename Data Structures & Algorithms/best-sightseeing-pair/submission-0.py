class Solution:
    def maxScoreSightseeingPair(self, values: List[int]) -> int:
        max_score = 0
        best = values[0]

        for j in range(1, len(values)):
            # Calculate the best score using current index j
            max_score = max(max_score, best + values[j] - j)

            # Update the best left-side value
            best = max(best, values[j] + j)

        return max_score
        #time and space is O(n) and O(1) respectively