import math
class Solution:
    def minimizedMaximum(self, n: int, quantities: List[int]) -> int:
        lo, hi = 1, max(quantities)
        while lo < hi:
            mid = (lo + hi) // 2
            # stores needed if each store holds at most mid products
            stores = 0
            for q in quantities:
                stores += math.ceil(q / mid)
            if stores <= n:
                hi = mid   # try smaller cap
            else:
                lo = mid + 1
        return lo
        

