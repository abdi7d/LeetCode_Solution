class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        n = len(graph)
        # 0 = unvisited, 1 = visiting (in current path), 2 = safe
        state = [0] * n
        
        def is_safe(node: int) -> bool:
            # If already visited, return True only if it was marked safe
            if state[node] != 0:
                return state[node] == 2
            
            # Mark as currently visiting
            state[node] = 1
            
            # Check all outgoing neighbors
            for neighbor in graph[node]:
                if not is_safe(neighbor):
                    return False
            
            # If all neighbors are safe, mark this node as safe
            state[node] = 2
            return True
        
        # Collect all nodes that are eventually safe
        return [i for i in range(n) if is_safe(i)]
