import heapq
class Solution:
    def score(self, cards: List[str], x: str) -> int:
        d={}
        for each in cards:
            if(each[1]==x):
                if(each[0] not in d):
                    d[each[0]]=0
                d[each[0]]+=1
        front=[]
        for key in d:
            front.append(d[key])
        heapq.heapify(front)
        res1=0
        cur=cur=heapq.heappop(front)
        while(front):
            nxt=heapq.heappop(front)
            res1+=min(nxt,cur)
            cur=abs(cur-nxt)
        d={}
        for each in cards:
            if(each[0]==x):
                if(each[1] not in d):
                    d[each[1]]=0
                d[each[1]]+=1
        back=[]
        for key in d:
            back.append(d[key])
        heapq.heapify(back)
        res2=0
        cur=heapq.heappop(back)
