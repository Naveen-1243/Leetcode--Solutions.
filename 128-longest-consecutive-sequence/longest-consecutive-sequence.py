class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        s=set(nums)
        max_count=0
        for i in s:
            if i-1 not in s:
                count=1
                while i+1 in s:
                    count += 1
                    i += 1
                max_count=max(max_count, count)
        return max_count