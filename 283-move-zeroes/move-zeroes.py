class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        # 0 1 0 3 12
        # l
        # r

        # 0 1 0 3 12
        #   r
        # l
        # swap if r not equal to 0

        # 1 0 0 3 12 
        #   l
        #     r
        
        # 1 0 0 3 12
        #   l   r   r!=0  swap
        
        # 1 3 0 0 12
        #     l   r
        #     r!=0 swap
        # 1 3 12 0 0

        l=0
        for r in range(len(nums)):
            if nums[r]!=0:
                nums[r],nums[l]=nums[l],nums[r]
                l+=1