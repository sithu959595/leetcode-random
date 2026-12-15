class Solution:
    def processStr(self, s: str) -> str:
        res=[]
        specials=["*","#","%"]
        def reverse():
            nonlocal res
            tem=[]
            for i in range(len(res)-1,-1,-1):
                tem.append(res[i])
            res=tem[:]
        def duplicate():
            for i in range(len(res)):
                res.append(res[i])
        for cur in s:
            if(cur=="%"):
                reverse()
            elif(cur=="#"):
                duplicate()
            elif(cur=="*"):
                res.pop()
            else:
                res.append(cur)

