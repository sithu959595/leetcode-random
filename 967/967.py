class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> list[int]:
        res=[]
        record=set()
        def recur(cur):
            last=cur%10
            if(len(str(cur))<n):
                insert=None
                if(last+k<10):
                    insert=last+k
                    recur((cur*10)+insert)
                if(last-k>=0):
                    insert=last-k
                    recur((cur*10)+insert)
            else:
                if(cur not in record):
                    res.append(cur)
                    record.add(cur)
        for i in range(1,10):
            recur(i)
        return res