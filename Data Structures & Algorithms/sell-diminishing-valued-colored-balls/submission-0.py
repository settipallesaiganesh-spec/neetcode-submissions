class Solution:
    def maxProfit(self, inventory: List[int], orders: int) -> int:
        MOD = 10**9 + 7

        inventory.sort(reverse=True)
        inventory.append(0)

        profit = 0
        colors = 1

        for i in range(len(inventory) - 1):
            if inventory[i] > inventory[i + 1]:
                count = (inventory[i] - inventory[i + 1]) * colors

                if orders >= count:
                    profit += (
                        (inventory[i] + inventory[i + 1] + 1)
                        * (inventory[i] - inventory[i + 1])
                        // 2
                    ) * colors

                    orders -= count

                else:
                    full, rem = divmod(orders, colors)

                    profit += (
                        (inventory[i] + inventory[i] - full + 1)
                        * full
                        // 2
                    ) * colors

                    profit += rem * (inventory[i] - full)

                    return profit % MOD

            colors += 1

        return profit % MOD
        #time and space is O(n*logn) and O(1) respectively