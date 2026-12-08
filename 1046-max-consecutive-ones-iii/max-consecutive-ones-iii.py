class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l=0
        res=0
        best=0

        zeros=0

        for r in range(len(nums)):
            if nums[r]==0:
                zeros += 1

                while zeros >k:
                    if nums[l]==0:
                        zeros -= 1
                    l+=1
                    
            res=r-l+1
            best=max(best,res)
        return best