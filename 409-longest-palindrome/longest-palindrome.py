class Solution:
    def longestPalindrome(self, s: str) -> int:
        
        d={}
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        print(d)
            
        odd=0
        x=False
        res=0
        for k,v in d.items():
            if v%2==0:
                res+=v
            else:
                odd += v-1
                x=True
        
        
        
        return res+odd+1 if x else res