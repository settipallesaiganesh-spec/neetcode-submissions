
class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        memo = {}

        def dfs(expr):
            if expr in memo:
                return memo[expr]

            res = []

            for i, ch in enumerate(expr):
                if ch in "+-*":
                    left = dfs(expr[:i])
                    right = dfs(expr[i + 1:])

                    for a in left:
                        for b in right:
                            if ch == "+":
                                res.append(a + b)
                            elif ch == "-":
                                res.append(a - b)
                            else:
                                res.append(a * b)

            # Base case: expression contains only a number
            if not res:
                res.append(int(expr))

            memo[expr] = res
            return res

        return dfs(expression)
        #time and space is O(4^n) and O(4^n) respectively
