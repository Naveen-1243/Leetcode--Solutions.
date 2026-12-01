class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        minimum=prices[0]     # 7 3 4 2 6  m->7 3 2 
        max_profit=0
        for i in prices[1:]:
            
            minimum=min(i,minimum)

            profit=i-minimum
            max_profit=max(max_profit,profit)
        return max_profit