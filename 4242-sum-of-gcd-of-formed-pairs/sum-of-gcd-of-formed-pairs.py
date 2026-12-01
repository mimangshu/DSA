from math import gcd

class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        mx = 0
        pre = []
        for x in nums:
            mx = max(mx, x)
            pre.append(gcd(x, mx))
        pre.sort()
        i, j = 0, len(pre) - 1
        total = 0
        while i < j:
            total += gcd(pre[i], pre[j])
            i += 1
            j -= 1
        return total