class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:
        nums.sort()

        # can we form at least p pairs, each with difference <= x?
        def can_form(x):
            pairs = 0
            j = 0
            while j < len(nums) - 1:
                if nums[j + 1] - nums[j] <= x:
                    pairs += 1
                    j += 2      # both indices are used, skip past them
                else:
                    j += 1      # nums[j] can't pair with its neighbor, move on
            return pairs >= p

        lo, hi = 0, nums[-1] - nums[0]
        while lo < hi:
            mid = (lo + hi) // 2
            if can_form(mid):
                hi = mid        # works, try a smaller limit
            else:
                lo = mid + 1    # too strict, loosen it
        return lo
            
            



        