import heapq
class Solution:
    def maxFreeTime(self, eventTime: int, startTime: List[int], endTime: List[int]) -> int:
        startTime=[0]+startTime+[eventTime]
        endTime=[0]+endTime+[eventTime]
        # print(startTime,endTime)
        space=[]
        l,m,r=0,1,2
        res=float("-inf")
        while(r<len(startTime)):
            mSize=endTime[m]-startTime[m]
            if(not space or mSize>-(space[0])): #cannot move the middle
                res=max(res,startTime[r]-endTime[l]-mSize)
            else:
                res=max(res,startTime[r]-endTime[l])
            heapq.heappush(space,-(startTime[m]-endTime[l]))
            # heapq.heappush(space,-(startTime[r]-endTime[m]))
            l+=1
            m+=1
            r+=1
        space=[]
        l,m,r=len(startTime)-3,len(startTime)-2,len(startTime)-1
        while(l>=0):
            mSize=endTime[m]-startTime[m]
            if(not space or mSize>-(space[0])):
                res=max(res,startTime[r]-endTime[l]-mSize)
            else:
                res=max(res,startTime[r]-endTime[l])
            heapq.heappush(space,-(startTime[m]-endTime[l]))
            heapq.heappush(space,-(startTime[r]-endTime[m]))
            l-=1
            m-=1
            r-=1
        return res