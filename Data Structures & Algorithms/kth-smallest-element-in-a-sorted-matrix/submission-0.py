class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        n = len(matrix)

        left = matrix[0][0]
        right = matrix[n - 1][n - 1]

        def countLessEqual(target):
            count = 0
            row = n - 1
            col = 0

            while row >= 0 and col < n:
                if matrix[row][col] <= target:
                    count += row + 1
                    col += 1
                else:
                    row -= 1

            return count

        while left < right:
            mid = (left + right) // 2

            if countLessEqual(mid) < k:
                left = mid + 1
            else:
                right = mid

        return left
        #time and space is O(n*logd) and O(1 ) respectively