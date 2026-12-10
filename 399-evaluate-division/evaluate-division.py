class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        g = defaultdict(list)
        for (a, b), v in zip(equations, values):
            g[a].append((b, v))
            g[b].append((a, 1.0 / v))

        def bfs(start, end):
            if start not in g or end not in g:
                return -1.0
            q, seen = deque([(start, 1.0)]), {start}
            while q:
                node, prod = q.popleft()
                if node == end:
                    return prod
                for nxt, w in g[node]:
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append((nxt, prod * w))
            return -1.0

        return [bfs(c, d) for c, d in queries]