class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:
        RED, BLUE = 0, 1
        adj = [[[] for _ in range(n)] for _ in range(2)]
        for u, v in redEdges:
            adj[RED][u].append(v)
        for u, v in blueEdges:
            adj[BLUE][u].append(v)

        # dist[node][color] = shortest alternating path ending with `color`
        INF = float("inf")
        dist = [[INF, INF] for _ in range(n)]
        dist[0][RED] = dist[0][BLUE] = 0

        q = deque([(0, RED), (0, BLUE)])
        while q:
            u, last_color = q.popleft()
            next_color = 1 - last_color
            for v in adj[next_color][u]:
                if dist[v][next_color] == INF:
                    dist[v][next_color] = dist[u][last_color] + 1
                    q.append((v, next_color))

        ans = []
        for d_red, d_blue in dist:
            best = min(d_red, d_blue)
            ans.append(-1 if best == INF else best)
        return ans
