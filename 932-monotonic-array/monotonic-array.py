class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        
        # increasing or decreasing
        #true
        # 1 2 3 3 4 true increase
        #4 3 3 2 1 true decreasing

        #123421 false

        inc=0
        dec=0
        eq=0
        N=len(nums)
        for i in range(1,N):
            if nums[i]>nums[i-1]:
                inc+=1
            
            if nums[i]<nums[i-1]:
                dec += 1

            if nums[i]==nums[i-1]:
                eq += 1
        if inc > 0 and dec > 0:
            return False
        return True