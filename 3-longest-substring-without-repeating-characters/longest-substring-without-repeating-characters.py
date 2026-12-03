class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        # "abcabcbb"
        # a 1  ab 2  abc3  bca3 cab3 abc3 cb2 b1 
        left=0
        maxi=0
        ss=set()
        N=len(s)
        for r in range(N):
            while s[r] in ss:
                ss.remove(s[left])
                left+=1
            
            ss.add(s[r])
            maxi = max(maxi, r-left+1)
        return maxi


