import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        max_heap = []
        for i in stones:
            heapq.heappush(max_heap, -i)
        while (len(max_heap) > 1):
            x = -heapq.heappop(max_heap)
            y = -heapq.heappop(max_heap)
            if (x == y):
                continue
            else: 
                new = abs(y-x)
                heapq.heappush(max_heap, -new)
        
        if (len(max_heap) == 1):
            return abs(max_heap[0])
        else:
            return 0

