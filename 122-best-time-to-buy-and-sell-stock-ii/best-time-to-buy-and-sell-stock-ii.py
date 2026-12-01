class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit=0
        N=len(prices)
        for i in range(1,N):
            if prices[i]>prices[i-1]:
                diff=prices[i]-prices[i-1]
                max_profit += diff
        return max_profit