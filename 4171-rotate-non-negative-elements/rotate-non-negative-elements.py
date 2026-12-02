class Solution:
    def rotateElements(self, nums: List[int], k: int) -> List[int]:
        pos=[]
        neg={}

        for i,val in enumerate(nums):
            if val>=0:
                pos.append(val)
            else:
                neg[i]=val 
        
        if len(pos)!=0:
            k=k%len(pos)
        pos=pos[k:]+pos[:k]

        l=0
        res=[]
        for i in range(len(nums)):
            if i in neg:
                res.append(neg[i])
            else:
                res.append(pos[l])
                l+=1
        return res
