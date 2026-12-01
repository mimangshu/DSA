from collections import deque

class Solution:
    def remainingMethods(self, n: int, k: int, invocations: list[list[int]]) -> list[int]:
        adj = [[] for _ in range(n)]
        for a, b in invocations:
            adj[a].append(b)

        sus = [False] * n
        sus[k] = True
        q = deque([k])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if not sus[v]:
                    sus[v] = True
                    q.append(v)

        # if any non-suspicious method calls a suspicious one, remove nothing
        for a, b in invocations:
            if not sus[a] and sus[b]:
                return list(range(n))

        return [i for i in range(n) if not sus[i]]