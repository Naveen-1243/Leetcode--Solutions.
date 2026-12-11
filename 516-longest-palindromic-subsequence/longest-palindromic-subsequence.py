class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        N=len(s)
        
        @cache
        def dp(i,j):
            
            if i>j:
                return 0
            if i==j:
                return 1

            if s[i]==s[j]:
                return 2 + dp(i+1,j-1)
            
            
            take=dp(i+1,j)
            skip=dp(i,j-1)

            return max(take,skip)
        return dp(0,N-1)
        