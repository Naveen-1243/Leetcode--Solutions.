class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        N=len(nums)
        heap=[-i for i in nums]        #max heap
        heapq.heapify(heap)


        for i in range(1,N,2):
            top=-heapq.heappop(heap)
            nums[i]=top
        
        for i in range(0,N,2):
            top=-heapq.heappop(heap)
            nums[i]=top