class Solution:
    def resultingString(self, s: str) -> str:
        pre=None
        cur=None
        yes=set()
        record=[True]*len(s)
        def isNei(first,second):
            sN=ord(second)-ord("a")
            neis=[(sN-1)%26,(sN+1)%26]
            fN=ord(first)-ord("a")
            if(fN in neis):
                return True
            else:
                return False
        l,r=0,1
        while(r<len(s)):
            while(l>=0 and r<len(s) and isNei(s[l],s[r])):
                record[l]=record[r]=False
                l-=1
                while(l<=0 and (not record[l])):
                    l-=1
                r+=1
                while(r<len(s) and (not record[r])):
                    r+=1
            l=r
            r+=1
        print(record)
        res=""
        for j in range(len(s)):
            if(record[j]):
                res+=s[j]
        return res
        

sol=Solution()
s = "abc"
print(sol.resultingString(s))

