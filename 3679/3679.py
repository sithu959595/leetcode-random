class Solution:
    def minArrivalsToDiscard(self, arrivals: List[int], w: int, m: int) -> int:
        l=r=0
        res=0
        record={}
        accept=[None]*len(arrivals)
        while(r<len(arrivals)):
            cur=arrivals[r]
            if(r-l+1>w):
                if(accept[l]):
                    record[arrivals[l]]-=1
                l+=1
            if(cur not in record):
                record[cur]=0
            print("at",r,record)
            if(record[cur]+1<=m):  #accept
                record[cur]+=1
                accept[r]=True
            else:      #discard
                res+=1
                accept[r]=False
            r+=1
        return res
