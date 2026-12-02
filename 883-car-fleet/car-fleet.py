class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        s=sorted(zip(position,speed))
        stack=[]
        for x in s[::-1]:
            p,s=x

            time = (target-p)/s

            if len(stack)==0 or time > stack[-1]:
                stack.append(time)
        return len(stack)