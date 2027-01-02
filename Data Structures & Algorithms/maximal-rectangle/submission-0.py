class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        rows, cols = len(matrix), len(matrix[0])
        heights = [0] * cols
        result = 0

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == "1":
                    heights[c] += 1
                else:
                    heights[c] = 0

            stack = []

            for i in range(cols + 1):
                h = heights[i] if i < cols else 0

                while stack and heights[stack[-1]] > h:
                    height = heights[stack.pop()]

                    width = i if not stack else i - stack[-1] - 1

                    result = max(result, height * width)

                stack.append(i)

        return result
        #time and space is O(rows*cols) and O(cols) respectively