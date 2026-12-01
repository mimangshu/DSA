from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []
        wlen = len(words[0])
        n = len(words)
        total = wlen * n
        need = Counter(words)
        res = []
        for offset in range(wlen):
            left = offset
            count = 0
            seen = Counter()
            for right in range(offset, len(s) - wlen + 1, wlen):
                w = s[right:right + wlen]
                if w in need:
                    seen[w] += 1
                    count += 1
                    while seen[w] > need[w]:
                        seen[s[left:left + wlen]] -= 1
                        left += wlen
                        count -= 1
                    if count == n:
                        res.append(left)
                        seen[s[left:left + wlen]] -= 1
                        left += wlen
                        count -= 1
                else:
                    seen.clear()
                    count = 0
                    left = right + wlen
        return res