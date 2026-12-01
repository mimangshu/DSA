class Solution:
    def pathsWithMaxScore(self, board: list[str]) -> list[int]:
        MOD = 10**9 + 7
        n = len(board)
        NEG = float('-inf')
        score = [[NEG] * n for _ in range(n)]
        ways = [[0] * n for _ in range(n)]
        score[n - 1][n - 1] = 0
        ways[n - 1][n - 1] = 1
        for i in range(n - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if board[i][j] == 'X' or (i == n - 1 and j == n - 1):
                    continue
                best = NEG
                cnt = 0
                for di, dj in ((1, 0), (0, 1), (1, 1)):
                    ni, nj = i + di, j + dj
                    if ni < n and nj < n and score[ni][nj] != NEG:
                        if score[ni][nj] > best:
                            best = score[ni][nj]
                            cnt = ways[ni][nj]
                        elif score[ni][nj] == best:
                            cnt += ways[ni][nj]
                if best == NEG:
                    continue
                val = 0 if board[i][j] == 'E' else int(board[i][j])
                score[i][j] = best + val
                ways[i][j] = cnt % MOD
        if score[0][0] == NEG:
            return [0, 0]
        return [score[0][0], ways[0][0]]