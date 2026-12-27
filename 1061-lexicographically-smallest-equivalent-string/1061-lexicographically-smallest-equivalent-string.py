class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        # Initially, each character (0-25) is its own parent
        parent = list(range(26))
        
        def find(x: int) -> int:
            if parent[x] != x:
                # Path compression
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x: int, y: int) -> None:
            rootX = find(x)
            rootY = find(y)
            if rootX != rootY:
                # Always attach the larger character to the smaller character
                if rootX < rootY:
                    parent[rootY] = rootX
                else:
                    parent[rootX] = rootY
        
        # Build equivalence groups
        for c1, c2 in zip(s1, s2):
            union(ord(c1) - ord('a'), ord(c2) - ord('a'))
            
        # Construct the lexicographically smallest equivalent string
        result = []
        for c in baseStr:
            smallest_char_idx = find(ord(c) - ord('a'))
            result.append(chr(smallest_char_idx + ord('a')))
            
        return "".join(result)
