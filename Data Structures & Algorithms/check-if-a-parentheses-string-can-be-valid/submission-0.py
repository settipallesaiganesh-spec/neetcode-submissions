class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        n = len(s)

        if n % 2 != 0:
            return False

        balance = 0

        # Left to right: check opening parentheses
        for i in range(n):
            if locked[i] == '0' or s[i] == '(':
                balance += 1
            else:
                balance -= 1

            if balance < 0:
                return False

        balance = 0

        # Right to left: check closing parentheses
        for i in range(n - 1, -1, -1):
            if locked[i] == '0' or s[i] == ')':
                balance += 1
            else:
                balance -= 1

            if balance < 0:
                return False

        return True
        #time and space is O(n) and O(1) respectively