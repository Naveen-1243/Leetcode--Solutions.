class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        
        zeros_count=0
        res=0
        best=0
        l=0
        for r in range(len(nums)):
            if nums[r]==0:
                zeros_count += 1

                while zeros_count > 1:
                    if nums[l] == 0:
                        zeros_count -= 1
                    l+=1
            res=r-l+1
            best=max(best,res)
        
        return best-1