class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        N=len(s)
        left=0
        set1=set()
        longest=0
        for right in range(N):
            while s[right] in set1:
                set1.remove(s[left])
                left+=1
            longest=max(longest,right-left+1)

            set1.add(s[right])
        return longest