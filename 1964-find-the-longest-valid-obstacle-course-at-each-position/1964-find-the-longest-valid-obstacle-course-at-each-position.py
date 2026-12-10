class Solution:
    def longestObstacleCourseAtEachPosition(self, obstacles: list[int]) -> list[int]:
        tails = []
        ans = []

        for h in obstacles:
            idx = bisect.bisect_right(tails, h)
            if idx == len(tails):
                tails.append(h)
            else:
                tails[idx] = h
            ans.append(idx + 1)

        return ans
