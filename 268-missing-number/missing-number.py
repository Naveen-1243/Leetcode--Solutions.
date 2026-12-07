class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        
        N=len(nums)

        # [3,0,1]   {0,1,3}  0 1 2 return 2

        s=set(nums)

        for i in range(0, N+1):
            if i not in s:
                return i
        
        return N