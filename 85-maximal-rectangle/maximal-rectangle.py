class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        if not matrix:
            return 0
        cols = len(matrix[0])
        heights = [0] * cols
        best = 0
        for row in matrix:
            for j in range(cols):
                heights[j] = heights[j] + 1 if row[j] == '1' else 0
            stack = []
            for i in range(cols + 1):
                h = heights[i] if i < cols else 0
                start = i
                while stack and stack[-1][1] > h:
                    idx, height = stack.pop()
                    best = max(best, height * (i - idx))
                    start = idx
                stack.append((start, h))
        return best