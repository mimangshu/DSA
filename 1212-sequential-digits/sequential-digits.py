class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        res = []
        s = "123456789"
        for length in range(len(str(low)), len(str(high)) + 1):
            for i in range(0, 10 - length):
                num = int(s[i:i + length])
                if low <= num <= high:
                    res.append(num)
        return res