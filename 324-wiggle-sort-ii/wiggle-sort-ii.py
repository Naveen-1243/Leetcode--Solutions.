class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        
        # 6 5 4 1 1 1
        # 3 3 2 2 1 1
        nums.sort(reverse=True)
        N=len(nums)
        res=[0]*N
        c=0
        for i in range(1,N,2):
            res[i]=nums[c]
            c+=1
        
        for i in range(0,N,2):
            res[i]=nums[c]
            c+=1
        nums[:]=res