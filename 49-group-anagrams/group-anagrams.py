class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # [eat,tea,ate] sort ->aet
        #[nat,tan] sort -> ant
        #[bat] sort -> abt 

        result=[]
        d={} # {aet:[eat,tea,ate],ant:[tan,ant],abt:[bat]}

        for i in strs:#eat
            sorted_string="".join(sorted(i)) #aet ["a","e","t"]

            if sorted_string in d:
                d[sorted_string].append(i)
            else:
                d[sorted_string]=[]
                d[sorted_string].append(i)
        
        for k,val in d.items():
            result.append(val)
        return result