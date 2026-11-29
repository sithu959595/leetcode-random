# class Solution:
#     def threeSum(self, nums: list[int]) -> list[list[int]]:
#         s=set()
#         LEN=len(nums)
#         res=[]
#         i=j=0
#         nums.sort()
#         while(i<LEN):
#             j=LEN-1
#             while(j>i):
#                 find=-(nums[i]+nums[j])
#                 if(find in s):
#                     res.append([nums[i],nums[j],find])
#                 s.add(nums[j])
#                 j-=1
#                 while(j-1>i and nums[j-1]==nums[j]):
#                     s.add(nums[j]) #tricky
#                     j-=1
#             s=set()
#             while(i+1<LEN and nums[i+1]==nums[i]):
#                 i+=1
#             i+=1
#         return res
                


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        s={}
        LEN=len(nums)
        res=[]
        i=j=0
        nums.sort()
        while(i<LEN):
            j=i+1
            for k in range(j,LEN):
                if(nums[k] not in s):
                    s[nums[k]]=0
                s[nums[k]]+=1
            while(j<LEN):
                s[nums[j]]-=1
                find=-(nums[i]+nums[j])
                if(find in s):
                    if(s[find]>0):
                        res.append([nums[i],nums[j],find])
                while(j+1<LEN and nums[j+1]==nums[j]):
                    j+=1
                    s[nums[j]]-=1
                j+=1
            s={}
            while(i+1<LEN and nums[i+1]==nums[i]):
                i+=1
            i+=1
        return res
                