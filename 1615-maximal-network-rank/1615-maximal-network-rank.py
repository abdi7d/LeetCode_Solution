class Solution:
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:
        degree = [0] * n
        connected = [[0] * n for _ in range(n)]

        for u, v in roads:
            degree[u] += 1
            degree[v] += 1
            connected[u][v] = 1
            connected[v][u] = 1

        max_rank = 0
        for i in range(n):
            for j in range(i + 1, n):
                rank = degree[i] + degree[j] - connected[i][j]
                if rank > max_rank:
                    max_rank = rank

        return max_rank
