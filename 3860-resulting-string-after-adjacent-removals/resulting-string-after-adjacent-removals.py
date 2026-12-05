class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        def fun(x):
            return ord(x) % ord('a')
        for i in s:
            stack.append(i)
            while len(stack)>=2 and (abs(fun(stack[-1]) - fun(stack[-2]))==1 or abs(fun(stack[-1]) - fun(stack[-2]))==25):
                stack.pop()
                stack.pop()
            
                
        return "".join(stack)