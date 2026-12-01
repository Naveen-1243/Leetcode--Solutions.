class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res=[]
        path=[]
    
        def back(i):
            if i == len(nums):
                res.append(path.copy())
                return

            #take
            path.append(nums[i])
            back(i+1)
            path.pop()
            
            #skip
            back(i+1)
            
        
        back(0)
        return res