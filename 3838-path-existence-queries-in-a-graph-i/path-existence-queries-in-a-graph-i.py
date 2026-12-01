class Solution:
    def pathExistenceQueries(self, n: int, nums: list[int], maxDiff: int, queries: list[list[int]]) -> list[bool]:
        comp = [0] * n
        for i in range(1, n):
            comp[i] = comp[i - 1] + (nums[i] - nums[i - 1] > maxDiff)
        return [comp[u] == comp[v] for u, v in queries]