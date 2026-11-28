class Solution:
    def maxArea(self, height: list[int]) -> int:
        l,r=0,len(height)-1
        res=0
        while(l<r):
            x=r-l
            water=x*min(height[l],height[r])
            res=max(res,water)
            if(height[l]<height[r]):
                l+=1
            else:
                r-=1
        return res




        