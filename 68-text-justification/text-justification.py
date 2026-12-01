class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        res = []
        i = 0
        n = len(words)
        while i < n:
            j = i
            line_len = 0
            while j < n and line_len + len(words[j]) + (j - i) <= maxWidth:
                line_len += len(words[j])
                j += 1
            gaps = j - i - 1
            if j == n or gaps == 0:
                line = " ".join(words[i:j])
                line += " " * (maxWidth - len(line))
            else:
                total_spaces = maxWidth - line_len
                each, extra = divmod(total_spaces, gaps)
                line = ""
                for k in range(i, j - 1):
                    line += words[k] + " " * (each + (1 if k - i < extra else 0))
                line += words[j - 1]
            res.append(line)
            i = j
        return res