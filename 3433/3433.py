import heapq
class Solution:
    def countMentions(self, numberOfUsers: int, events: List[List[str]]) -> List[int]:
        e=[[int(time),data,typ] for [typ,time,data] in events]
        e.sort()
        offh=[] #[backTime,id]
        online=set([i for i in range(numberOfUsers)])
        res=[0]*numberOfUsers
        def HERE():
            for i in range(numberOfUsers):
                if(i in online):
                    res[i]+=1
        def ALL():
            for i in range((numberOfUsers)):
                res[i]+=1
        def mentionIDs(ids):
            for id in ids:
                res[id]+=1
        for event in e:
            [time,data,typ]=event
            while(offh and offh[0][0]<=time):
                back=heapq.heappop(offh)
                backid=back[1]
                online.add(backid)
            if(typ=="OFFLINE"):
                id=int(data)
                online.remove((id))
                heapq.heappush(offh,[(time)+60,id])
            elif(typ=="MESSAGE"):
                if(data=="ALL"):
                    ALL()
                elif(data=="HERE"):
                    HERE()
                else:
                    tem=data.split(" ")
                    ids=[]
                    for each in tem:
                        ids.append(int(each[2:]))
                    mentionIDs(ids)
        return res
                    