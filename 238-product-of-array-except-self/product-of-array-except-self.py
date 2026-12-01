class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
        #[2,0,3,4]
        #[2,3,0,4,0,6]
        #[1,2,3,4]
        #24%1 24%2 24%3 24%4
        res=[]
        N=len(nums)
        #2 or more 0's
        if nums.count(0)>1:
            return [0]*N

        #product
        product=1
        for i in nums:
            if i!=0:
                product *= i
                
        #zero count
        zero_count=0
        for i in nums:
            if i == 0:
                zero_count += 1
        
        if zero_count==1:
            for i in nums:
                if i ==0:
                    res.append(product)
                else:
                    res.append(0)
        else:
            for i in nums:
                res.append(product//i)
        return res