from collections import deque 
class Router:

    def __init__(self, memoryLimit: int):
        self.limit=memoryLimit
        self.h={} #destination->[timestamp] timestamp[source,destination,timestamp]
        self.order=deque()  #[timestamp,source,destination]
        self.isExist=set()

    def search(self,des,time):
        arr=self.h[des]
        l,r=0,len(arr)-1
        while(l<=r):
            m=(l+r)//2
            cur=arr[m][2]
            if(cur==time):
                return m
            elif(time<cur):
                r=m-1
            elif(cur<time):
                l=m+1
        return l

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        if(destination not in self.h):
            self.h[destination]=deque()
        # print(source,destination,timestamp)
        if(len(self.order)>=self.limit):
            self.forwardPacket()
        if((source,destination,timestamp) in self.isExist):
            print("*")
            return False
        else:
            print("**")
            self.h[destination].append([source,destination,timestamp])
            self.order.append([timestamp,source,destination])
            self.isExist.add((source,destination,timestamp))
            # print(self.h)
            return True

    def forwardPacket(self) -> List[int]:
        if(self.order):
            [timestamp,source,destination]=self.order.popleft()
            self.isExist.remove((source,destination,timestamp))
            return self.h[destination].popleft()
        else:
            return []

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        s=self.search(destination,startTime)
        e=self.search(destination,endTime)
        count=e-s+1
        print(s,e,self.h[destination])
        if(e>=len(self.h[destination]) or self.h[destination][e][1]!=endTime):
            if(e>=len(self.h[destination])):
                print("hi")
            if(self.h[destination][e][1]!=endTime):
                print("fdafds")
            # print("***")
            count-=1
        return count


# Your Router object will be instantiated and called as such:
# obj = Router(memoryLimit)
# param_1 = obj.addPacket(source,destination,timestamp)
# param_2 = obj.forwardPacket()
# param_3 = obj.getCount(destination,startTime,endTime)