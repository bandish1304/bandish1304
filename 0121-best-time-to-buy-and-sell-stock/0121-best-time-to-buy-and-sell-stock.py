class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # First we have to set min and max
        min = float("inf")
        max = 0

        for price in prices:
            if price < min:
                min = price   

            profit = price - min
            if profit > max:
                max = profit
        return max   

