class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        #sort
        intervals.sort()
        result=[]
        first=intervals[0][0]
        second=intervals[0][1]

        for x in intervals[1:]:
            start,end=x

            if start<=second:
                second=max(second,end)
            else:
                result.append([first,second])
                first=start
                second=end
        result.append([first,second])
        return result