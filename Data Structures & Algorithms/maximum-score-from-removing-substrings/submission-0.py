class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
        def remove_pair(s, first, second, points):
            stack = []
            score = 0

            for char in s:
                if stack and stack[-1] == first and char == second:
                    stack.pop()
                    score += points
                else:
                    stack.append(char)

            return "".join(stack), score

        total = 0

        # Always remove the higher-scoring pair first.
        if x >= y:
            s, score = remove_pair(s, 'a', 'b', x)
            total += score

            s, score = remove_pair(s, 'b', 'a', y)
            total += score
        else:
            s, score = remove_pair(s, 'b', 'a', y)
            total += score

            s, score = remove_pair(s, 'a', 'b', x)
            total += score

        return total
        #time and space is O(n) and O(n) respectively