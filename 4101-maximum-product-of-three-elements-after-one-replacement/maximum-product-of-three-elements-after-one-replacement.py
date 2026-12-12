class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        nums.sort()
        first_two=nums[0]*nums[1]
        last_two=nums[-1]*nums[-2]
        first_last=nums[0]*nums[-1]
        res1=0
        res2=0
        res3=0
        if first_two < 0:
            res1=first_two * (-(10**5))
        else:
            res1=first_two * (10**5)
        
        if last_two < 0:
            res2=last_two * (-(10**5))
        else:
            res2=last_two * (10**5)

        if first_last < 0:
            res3=first_last * (-(10**5))
        else:
            res3=first_last * (10**5)
        return max(res1,res2,res3)