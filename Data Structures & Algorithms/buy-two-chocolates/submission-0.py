class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        prices.sort()

        total = prices[0] + prices[1]

        if total <= money:
            return money - total

        return money
        #time and space is O(n*logn) and O(1) respectively