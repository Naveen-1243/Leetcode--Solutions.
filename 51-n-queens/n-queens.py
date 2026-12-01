class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        
        col=set()
        pos_d=set()
        neg_d=set()

        res=[]
        board=[["."]*n for _ in range(n)]

        def back(r):
            if r == n:
                res.append(["".join(row) for row in board])
                return
            for c in range(n):
                if c in col or (r+c) in pos_d or (r-c) in neg_d:
                    continue
                
                col.add(c)
                pos_d.add(r+c)
                neg_d.add(r-c)
                board[r][c]="Q"
                back(r+1)

                board[r][c]="."
                col.remove(c)
                pos_d.remove(r+c)
                neg_d.remove(r-c)

        back(0)
        return res