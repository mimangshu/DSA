class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []  # indices with increasing heights
        best = 0
        heights.append(0)
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                best = max(best, height * (i - idx))
                start = idx
            stack.append((start, h))
        heights.pop()
        return best