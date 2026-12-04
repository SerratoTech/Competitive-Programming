class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        max_profit = 0
        higher = prices[-1]

        for i in range(n - 1, -1, -1):
            price = prices[i]
            higher = max(higher, price)
            max_profit = max(max_profit, higher - price)
    
        return max_profit