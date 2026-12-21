class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        highest, lowest = prices[0], prices[0]
        for price in prices:
            if price > lowest:
                max_profit = max(max_profit, price - lowest)
            elif price < lowest:
                lowest = min(lowest, price)
        
        return max_profit