import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        
        def good(target):
            total=0
            total += target // a
            total += target //b
            total += target // c

            total -= target // lcm(a,b)
            total -= target // lcm(a,c)
            total -= target // lcm(b,c)

            total += target // lcm(a,b,c)
            return total >= n
        
        
        l=1
        r=10**12
        while l<r:
            mid=(l+r)//2

            if good(mid):
                r=mid
            else:
                l=mid+1
        return l