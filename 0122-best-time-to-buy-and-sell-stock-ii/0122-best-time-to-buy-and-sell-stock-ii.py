class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # First we initialize everything
        i = 0
        low = 0
        high = 0
        n = len(prices)
        profit = 0
        
        # now we loop
        # find the lowest point
        while i < n-1:
            while i < n-1 and prices[i] >= prices[i+1]:
                i += 1
            low = prices[i]
        # Now find the highest point
            while i < n-1 and prices[i] <= prices[i+1]:
                i += 1
            high = prices[i]
                
        # now calculate the profit
            profit = profit + high - low
        return profit
            
        