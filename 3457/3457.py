import heapq
import math
class Solution:
    def maxWeight(self, pizzas: List[int]) -> int:
        piz=[-each for each in pizzas]
        heapq.heapify(piz)
        d=len(piz)/4
        odd=math.ceil(d/2)
        even=d-odd
        res=0
        for i in range(int(odd)):
            res+=-heapq.heappop(piz)
        for j in range(int(even)):
            tem=-heapq.heappop(piz)
            res+=-heapq.heappop(piz)
        return res