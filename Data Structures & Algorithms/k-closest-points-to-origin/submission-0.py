class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        res = []
        for x, y in points:
            length = math.sqrt(x**2 + y**2)
            heapq.heappush(h, (length, [x, y]))

        for i in range(k):
            x, coord = heapq.heappop(h)
            res.append(coord)
        return res
            