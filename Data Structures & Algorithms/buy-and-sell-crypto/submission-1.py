class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        stock_return = 0
        price_in = prices[0]
        for price in prices:
            price_in = min(price_in, price)
            stock_return = max(stock_return, price - price_in)
        return stock_return
            