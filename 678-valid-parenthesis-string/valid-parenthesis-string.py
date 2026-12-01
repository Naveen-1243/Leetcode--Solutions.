class Solution:
    def checkValidString(self, s: str) -> bool:
        
        l=0
        h=0

        for i in s:
            if i == "(":
                l+=1
                h+=1
            elif i == ")":
                l-=1
                h-=1
            else:
                l-=1
                h+=1
            
            if h<0:
                return False
            if l<0:
                l=0
        return l==0