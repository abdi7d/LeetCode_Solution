class Solution:
    def numSimilarGroups(self, strs: list[str]) -> int:
        n = len(strs)
        parent = list(range(n))
        groups = n

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])  # Path compression
            return parent[x]

        def union(x: int, y: int) -> bool:
            root_x, root_y = find(x), find(y)
            if root_x != root_y:
                parent[root_x] = root_y
                return True
            return False

        def is_similar(a: str, b: str) -> bool:
            diff = 0
            for ch1, ch2 in zip(a, b):
                if ch1 != ch2:
                    diff += 1
                    if diff > 2:  # Early exit optimization
                        return False
            return True

        # Check all pairs of strings
        for i in range(n):
            for j in range(i + 1, n):
                if is_similar(strs[i], strs[j]):
                    if union(i, j):
                        groups -= 1

        return groups
