class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack=0
        cur=""
        res=[]
        def recur(stack,cur,remain):
            if(not remain and not stack):
                res.append(cur)
                return 
            if(stack):
                recur(stack-1,cur+")",remain)
            if(remain):
                recur(stack+1,cur+"(",remain-1)
        recur(0,"",n)
        return res