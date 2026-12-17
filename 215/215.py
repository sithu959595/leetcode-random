import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        h=[]
        for each in nums:
            heapq.heappush(h,-each)
        res=None
        for i in range(k):
            res=-heapq.heappop(h)
        return res