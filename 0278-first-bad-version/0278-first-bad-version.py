# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        
        while left < right:
            # Prevents integer overflow in languages like C++/Java
            mid = left + (right - left) // 2
            
            if isBadVersion(mid):
                # mid could be the first bad version, so keep it in the search space
                right = mid
            else:
                # mid is good, so the first bad version must be strictly after mid
                left = mid + 1
                
        # When left == right, we have narrowed down to the first bad version
        return left
