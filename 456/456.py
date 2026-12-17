import heapq
class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        n=[[nums[i],i] for i in range(len(nums))]
        n.sort()
        nn=[]
        h=[]
        biggest=float("-inf")
        for j in range(len(nums)-1,-1,-1):
            cur=n[j]
            biggest=max(biggest,cur[1])
