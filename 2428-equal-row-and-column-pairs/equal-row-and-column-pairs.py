class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        n=len(grid)
        
        count=0
        res=[]
        ans=[]
        for r in range(n):
            res1=[]
            ans1=[]
            for c in range(n):
                res1.append(grid[r][c])
                ans1.append(grid[c][r])
            
            res.append(tuple(res1))
            ans.append(tuple(ans1))
            
        for row in res:
            for col in ans:
                if row == col:
                    count += 1
        return count