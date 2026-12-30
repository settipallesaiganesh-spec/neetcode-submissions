
class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)

        result = [-1] * n
        stack = []

        # Traverse the array twice to handle circularity
        for i in range(2 * n):
            idx = i % n

            # Find next greater elements
            while stack and nums[stack[-1]] < nums[idx]:
                prev_idx = stack.pop()
                result[prev_idx] = nums[idx]

            # Push indices only during the first traversal
            if i < n:
                stack.append(idx)

        return result
        #time and space is O(n) and O(n) respectively
