class Solution:
    def maxScore(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0] * nums[0]
        best=math.lcm(*nums) * math.gcd(*nums)
        N=len(nums)
        for i in range(N):
            res=[]
            for j in range(N):
                if i!=j:
                    res.append(nums[j])
            
            ans=math.lcm(*res) * math.gcd(*res)
            best=max(ans, best)
        
        return best