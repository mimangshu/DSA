class Solution:
    def longestSubsequence(self, nums: list[int]) -> int:
        total = 0
        for x in nums:
            total ^= x
        if total != 0:
            return len(nums)
        # total XOR is 0: drop one element to make it non-zero, which works
        # as long as at least one non-zero element exists
        if any(nums):
            return len(nums) - 1
        return 0