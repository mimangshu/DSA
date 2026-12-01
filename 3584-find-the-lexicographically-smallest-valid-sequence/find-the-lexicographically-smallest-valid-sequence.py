class Solution:
    def validSequence(self, word1: str, word2: str) -> list[int]:
        n, m = len(word1), len(word2)
        # suf[j] = largest start index in word1 such that word2[j:] matches
        # exactly as a subsequence of word1[suf[j]:]; -1 if impossible
        suf = [-1] * (m + 1)
        suf[m] = n
        j = m - 1
        for i in range(n - 1, -1, -1):
            if j >= 0 and word1[i] == word2[j]:
                suf[j] = i
                j -= 1

        res = []
        changed = False
        i = 0
        for j in range(m):
            while i < n:
                if word1[i] == word2[j]:
                    res.append(i)
                    i += 1
                    break
                if not changed and suf[j + 1] > i:
                    changed = True
                    res.append(i)
                    i += 1
                    break
                i += 1
            else:
                return []
        return res