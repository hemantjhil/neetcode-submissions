class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy=prices[0]
        maxProfit=0
        for price in prices:
            buy=min(buy,price)
            profit=price-buy
            maxProfit=max(profit,maxProfit)
        return maxProfit
        