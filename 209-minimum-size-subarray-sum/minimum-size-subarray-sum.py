class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        N=len(nums)

        l=0
        total=0
        mini=float('inf')
        for r in range(N):
            total += nums[r]
            
            while total >=target:
                mini=min(mini,r-l+1)
                total -= nums[l]
                l+=1

        return mini if mini != float('inf') else 0