class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        answer=[]
        res=[]
        N=len(nums)

        def backtrack(i):
            if i == N:
                answer.append(res.copy())
                return
            
            res.append(nums[i])
            backtrack(i+1)
            res.pop()

            backtrack(i+1)
            

        backtrack(0)
        return answer