class Solution:
    def findRightInterval(self, intervals: list[list[int]]) -> list[int]:
        n = len(intervals)
        sorted_starts = sorted((start, i) for i, (start, _) in enumerate(intervals))
        starts = [start for start, _ in sorted_starts]

        result = [-1] * n
        for i, (_, end) in enumerate(intervals):
            pos = bisect_left(starts, end)
            if pos < n:
                result[i] = sorted_starts[pos][1]
        return result
