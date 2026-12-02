class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        
        if numRows == 1:
            return [[1]]
        if numRows == 2:
            return [[1],[1,1]]
        last=[1,1]
        res=[[1],[1,1]]
        for i in range(2,numRows):
            x=[]
            for j in range(1,len(last)):
                x.append(last[j]+last[j-1])
            last=[1]+x+[1]
            res.append(last)
        return res