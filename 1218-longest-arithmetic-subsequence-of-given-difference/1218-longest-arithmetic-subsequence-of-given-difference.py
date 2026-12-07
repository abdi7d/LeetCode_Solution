class Solution:
    def longestSubsequence(self, arr: list[int], difference: int) -> int:
        dp: dict[int, int] = {}
        best = 0

        for x in arr:
            dp[x] = dp.get(x - difference, 0) + 1
            if dp[x] > best:
                best = dp[x]

        return best
