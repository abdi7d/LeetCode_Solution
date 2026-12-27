class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        parent = list(range(26))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving
                x = parent[x]
            return x

        def union(x: int, y: int) -> None:
            rx, ry = find(x), find(y)
            if rx != ry:
                parent[ry] = rx

        # Pass 1: merge equal variables
        for eq in equations:
            if eq[1] == "=":
                union(ord(eq[0]) - ord("a"), ord(eq[3]) - ord("a"))

        # Pass 2: check inequalities for conflicts
        for eq in equations:
            if eq[1] == "!":
                if find(ord(eq[0]) - ord("a")) == find(ord(eq[3]) - ord("a")):
                    return False

        return True
