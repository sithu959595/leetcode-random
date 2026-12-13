class Solution:
    def resultingString(self, s: str) -> str:
        def isAdjac(A,B):
            nA=ord(A)-ord("a")
            nB=ord(B)-ord("a")
            neis=[(nB-1)%26,(nB+1)%26]
            if(nA in neis):
                return True
            else:
                return False

        stack=[]
        for i in range(len(s)):
            cur=s[i]
            if(stack and isAdjac(stack[-1],cur)):
                stack.pop()
            else:
                stack.append(cur)
        return "".join(stack)

print(-1%26)
