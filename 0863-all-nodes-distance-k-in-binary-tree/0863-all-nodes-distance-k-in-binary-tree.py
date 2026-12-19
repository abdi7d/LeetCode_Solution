# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        # Step 1: Map each node to its parent
        parent_map = {}
        
        def map_parents(node: TreeNode, parent: TreeNode = None):
            if not node:
                return
            parent_map[node] = parent
            map_parents(node.left, node)
            map_parents(node.right, node)
            
        map_parents(root)
        
        # Step 2: Run BFS starting from the target node
        queue = deque([(target, 0)])
        visited = {target}
        result = []
        
        while queue:
            node, dist = queue.popleft()
            
            # Once we reach distance k, collect this node and any others at distance k
            if dist == k:
                result.append(node.val)
                continue
            
            # Explore all 3 possible directions: left child, right child, and parent
            for neighbor in (node.left, node.right, parent_map[node]):
                if neighbor and neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, dist + 1))
                    
        return result
