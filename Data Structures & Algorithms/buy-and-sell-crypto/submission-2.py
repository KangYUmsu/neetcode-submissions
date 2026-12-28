class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        stock_return = 0
        price_in = prices[0]
        for i in range(n):
            price_in = min(price_in, prices[i])
            stock_return = max(stock_return, prices[i] - price_in)
        return stock_return
            
