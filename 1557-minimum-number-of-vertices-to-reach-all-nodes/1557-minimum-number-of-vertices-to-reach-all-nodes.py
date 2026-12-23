class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        # Track nodes that have at least one incoming edge
        has_incoming_edge = [False] * n
        
        for _, to_node in edges:
            has_incoming_edge[to_node] = True
            
        # Collect all nodes with an in-degree of 0
        return [node for node in range(n) if not has_incoming_edge[node]]
