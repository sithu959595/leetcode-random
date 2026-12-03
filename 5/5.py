class Solution:
    def longestPalindrome(self, s: str) -> str:
        res=""
        expect=None
        for i in range(len(s)):
            for j in range(i,len(s)):
                if(not expect):
                    # print("**")
                    if(j-1>=i):
                        if(j-2>=i and s[j-2]==s[j]):     #aa
                            if(len(res)<3):
                                res=s[j-2:j+1]
                            expect=j-3 if j-3>=i else None
                            # print("***",res)
                        elif(s[j-1]==s[j]):
                            # print("dfdsfsd",res)
                            if(len(res)<2):
                                res=s[j-1:j+1]
                            expect=j-2 if j-2>=i else None
                            # print("*",res,expect)
                    else:
                        if(len(res)==0):
                            res=s[j]
                else:
                    if(s[expect]==s[j]):
                        if(len(res)<(j-expect+1)):
                            res=s[expect:j+1]
                        expect-=1
                        if(expect<i):
                            expect=None
                    else:
                        expect=None
        return res

sol=Solution()

s = "aaaa"
print(sol.longestPalindrome(s))
    # abccba

    # bbcacbb
    # bbcaa