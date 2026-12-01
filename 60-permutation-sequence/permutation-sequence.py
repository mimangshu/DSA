from math import factorial

class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        digits = [str(i) for i in range(1, n + 1)]
        k -= 1
        res = []
        for i in range(n, 0, -1):
            f = factorial(i - 1)
            idx = k // f
            res.append(digits.pop(idx))
            k %= f
        return "".join(res)