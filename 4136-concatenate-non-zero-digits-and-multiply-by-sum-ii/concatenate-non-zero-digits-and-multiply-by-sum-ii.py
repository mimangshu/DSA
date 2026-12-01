class Solution:
    def sumAndMultiply(self, s: str, queries: list[list[int]]) -> list[int]:
        MOD = 10**9 + 7
        m = len(s)
        # cnt[i]: number of non-zero digits in s[:i]
        # val[i]: concatenated non-zero digits of s[:i] as a number mod MOD
        # sm[i]: sum of digits in s[:i]
        cnt = [0] * (m + 1)
        val = [0] * (m + 1)
        sm = [0] * (m + 1)
        pw = [1] * (m + 1)
        for i, ch in enumerate(s):
            d = int(ch)
            cnt[i + 1] = cnt[i]
            val[i + 1] = val[i]
            sm[i + 1] = sm[i] + d
            if d:
                cnt[i + 1] += 1
                val[i + 1] = (val[i] * 10 + d) % MOD
            pw[i + 1] = pw[i] * 10 % MOD

        res = []
        for l, r in queries:
            k = cnt[r + 1] - cnt[l]
            x = (val[r + 1] - val[l] * pw[k]) % MOD
            total = sm[r + 1] - sm[l]
            res.append(x * total % MOD)
        return res