class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        p=[prices[l]*strategy[l] for l in range(len(prices))]
        front=[]
        back=[]
        b=[]    #original prices
        total=0
        cur=0
        for i in range(len(p)):
            cur+=p[i]
            total+=prices[i]
            front.append(cur)
        for i in range(len(p)):
            back.append(cur)
            b.append(total)
            total-=prices[i]
            cur-=p[i]

        print(front)
        print(back)
        print(p)
        res=float("-inf")
        dist=int(k/2)
        for j in range(len(prices)-k+1):
            left=front[j-1] if j-1>=0 else 0
            right=back[j+k] if j+k<len(prices) else 0
            sVal=p[j+dist]-(p[j+k] if j+k<len(prices) else 0)
            s=left+right+sVal
            res=max(s,res)
        return res