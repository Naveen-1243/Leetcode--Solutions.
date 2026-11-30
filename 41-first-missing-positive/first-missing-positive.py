class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        
        s=set(nums) #{0,1,2,3,4,5,6}->7 
        m=max(nums)
        if m<=0:
            return 1
        mini=min(nums)
        N=len(nums)
        for i in range(1,m+1):
            if i not in s:
                return i
        return m+1