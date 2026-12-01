class Solution:
    def isValid(self, s: str) -> bool:
        
        #  () valid
        #  ([]) valid
        #  )( not
        # ()) not 
        # [(]) not

        # (   -> )
        #[   -> ]
        #{  -> }

        #(){}[](  not  stack empty or not

        stack=[]
        opened=["(","[","{"]
        d={")":"(","]":"[","}":"{"} 

        for i in s:
            if i in opened:
                stack.append(i)
            else:
                if stack:
                    if d[i] != stack[-1]:
                        return False
                    else:
                        stack.pop()
                else:
                    return False
        return len(stack)==0













