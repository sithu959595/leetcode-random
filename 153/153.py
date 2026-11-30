class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r=0,len(nums)-1
        while(l<=r):
            m=(l+r)//2
            if(nums[m]<nums[r]):         #order
                r=m
            elif(nums[m]>nums[r]): #disorder
                l=m+1
            else:
                l=m+1
        return nums[r]