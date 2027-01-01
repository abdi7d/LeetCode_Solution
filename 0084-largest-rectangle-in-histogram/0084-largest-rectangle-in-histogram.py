class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack: list[int] = []
        max_area = 0
        extended = heights + [0]  # Sentinel to flush remaining bars

        for i, h in enumerate(extended):
            while stack and heights[stack[-1]] >= h:
                height = heights[stack.pop()]
                left = stack[-1] if stack else -1
                width = i - left - 1
                max_area = max(max_area, height * width)
            stack.append(i)

        return max_area
