class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        
        d={}
        for i in words:
            if i in d:
                d[i] += 1
            else:
                d[i]=1


        res=sorted(d.items(), key=lambda x: (-x[1],x[0]))
        print(res)
        answer=[]
        for i in range(k):
            answer.append(res[i][0])
        return answer