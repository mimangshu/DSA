from collections import defaultdict

class Solution:
    def maxSubarrayLength(self, nums: list[int], k: int) -> int:
        freq = defaultdict(int)
        l = 0
        best = 0
        for r, x in enumerate(nums):
            freq[x] += 1
            while freq[x] > k:
                freq[nums[l]] -= 1
                l += 1
            best = max(best, r - l + 1)
        return best