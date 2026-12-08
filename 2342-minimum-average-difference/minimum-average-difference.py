class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        N=len(nums)
        x=0
        y=sum(nums)
        mini=float('inf')
        res=0
        
        for i in range(N):
            x+=nums[i]
            y-=nums[i]

            left=x//(i+1)
            right=y//(N-i-1) if i!=N-1 else 0
            
            diff=abs(left-right)

            if diff < mini:
                mini=diff
                res=i
        return res