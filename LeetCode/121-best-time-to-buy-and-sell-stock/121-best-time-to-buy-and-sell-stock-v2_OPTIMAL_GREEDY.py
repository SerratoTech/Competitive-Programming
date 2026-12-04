class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        cost_price = prices[0]
        selling_price = prices[0]
        
        for price in prices:
            if price < cost_price:
                cost_price = price
                selling_price = price
            elif price > selling_price:
                selling_price = price
                max_profit = max(max_profit, selling_price - cost_price)    
        return max_profit