class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        
        x=""
        for i in digits:
            x+=str(i)
        
        y=int(x)+1
        
        res=[]
        for i in str(y):
            res.append(int(i))
        
        return res