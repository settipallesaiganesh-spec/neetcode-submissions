
class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        buy = float('-inf')
        sell = 0
        cooldown = 0

        for price in prices:
            prev_buy = buy
            prev_sell = sell
            prev_cooldown = cooldown

            buy = max(prev_buy, prev_cooldown - price)

            sell = prev_buy + price

            cooldown = max(prev_cooldown, prev_sell)

        return max(sell, cooldown)
