class Solution:
    def uniqueXorTriplets(self, nums: list[int]) -> int:
        vals = set(nums)
        # all pairwise XORs (including i == j, giving 0)
        pairs = {0}
        for a in vals:
            for b in vals:
                pairs.add(a ^ b)
        # triplet XOR = (pair XOR) ^ third element
        res = set()
        for p in pairs:
            for c in vals:
                res.add(p ^ c)
        return len(res)