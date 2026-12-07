class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        
        #nums=[1,2,1]

        #[1,2,1,1,2,1]

        #return nums + nums # [1,2,1] + [1,2,1] => [1,2,1,1,2,1]

        res=[]
        for i in nums:
            res.append(i)
        
        for i in nums:
            res.append(i)
        
        return res