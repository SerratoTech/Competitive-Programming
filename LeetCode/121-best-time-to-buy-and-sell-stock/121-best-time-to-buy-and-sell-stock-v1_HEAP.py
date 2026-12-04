import heapq

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        priority_queue = []
        heapq.heappush(priority_queue, -prices[-1])

        for price in reversed(prices[:-1]):
            higher = -priority_queue[0]
            max_profit = max(max_profit, higher - price)
            heapq.heappush(priority_queue, -price)
    
        return max_profit