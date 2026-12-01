class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        biggest=0
        smallest=float("-inf")
        for each in weights:
            biggest+=each
            smallest=max(smallest,each)
        res=0
        l,r=smallest,biggest
        print(l,r)
        def check(s):
            d=1
            ship=0
            for each in weights:
                if(ship+each>s):
                    d+=1
                    ship=0
                ship+=each
            print("*",s,d,d<=days)
            return d<=days
        while(l<=r):
            m=(l+r)//2
            print(m)
            if(check(m)):
                res=m
                r=m-1
            else:
                l=m+1
                # return res
        return res