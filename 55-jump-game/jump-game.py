class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if len(nums)==1:
            return True
        maxi=0
        N=len(nums)
        for index, val in enumerate(nums):
            maxi=max(maxi,index + val)  

            if index>=maxi:
                return False
            
            if maxi >= N-1:
                return True
        
        # 2  ind=0 v=2 max=2 