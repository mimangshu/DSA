class Solution:
    def smallestPalindrome(self, s: str) -> str:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        half = []
        mid = ""
        for i in range(26):
            half.append(chr(97 + i) * (cnt[i] // 2))
            if cnt[i] % 2:
                mid = chr(97 + i)
        left = "".join(half)
        return left + mid + left[::-1]