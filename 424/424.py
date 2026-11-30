class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d={}
        l=r=0
        res=0
        while(r<len(s)):
            if(s[r] not in d):
                d[s[r]]=0
            d[s[r]]+=1
            largest=0
            add=0
            for each in d:
                add+=d[each]
                largest=max(largest,d[each])
            replace=add-largest
            if(replace<=k):
                res=max(res,r-l+1)
            while(replace>k):
                d[s[l]]-=1
                if(d[s[l]]==0):
                    del d[s[l]]
                l+=1
                add=largest=0
                for each in d:
                    add+=d[each]
                    largest=max(largest,d[each])
                replace=add-largest
            r+=1
        return res
