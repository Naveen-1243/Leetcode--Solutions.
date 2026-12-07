class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        l=0
        N=len(nums)
        for r in range(N):
            if nums[r] != 0:
                nums[r],nums[l]=nums[l],nums[r] 
                l+=1
        