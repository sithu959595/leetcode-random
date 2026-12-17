class Solution:
    def partitionString(self, s: str) -> List[str]:
        u=set()
        i=0
        res=[]
        cur=""
        while(i<len(s)):
            cur+=s[i]
            if(cur not in u):
                res.append(cur)
                u.add(cur)
                cur=""
            i+=1
        return res