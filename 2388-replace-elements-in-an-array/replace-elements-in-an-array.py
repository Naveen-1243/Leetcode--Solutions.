class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={v: i for i,v in enumerate(nums)}
        for x,y in operations:
            index=d[x]
            nums[index]=y
            del d[x]
            d[y]=index
        return nums