class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        total_len, quads = len(nums), []
        for first in range(total_len - 3):
            if first and nums[first] == nums[first - 1]: continue
            for second in range(first + 1, total_len - 2):
                if second > first + 1 and nums[second] == nums[second - 1]: continue
                lo, hi = second + 1, total_len - 1
                while lo < hi:
                    acc = nums[first] + nums[second] + nums[lo] + nums[hi]
                    if acc == target:
                        quads.append([nums[first], nums[second], nums[lo], nums[hi]])
                        lo, hi = lo + 1, hi - 1
                        while lo < hi and nums[lo] == nums[lo - 1]: lo += 1
                        while lo < hi and nums[hi] == nums[hi + 1]: hi -= 1
                    elif acc < target: lo += 1
                    else: hi -= 1
        return quads
