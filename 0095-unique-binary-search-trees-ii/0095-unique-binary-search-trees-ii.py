from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def generateTrees(self, n: int) -> List[Optional[TreeNode]]:
        if n == 0:
            return []
        
        memo = {}

        def build(start: int, end: int) -> List[Optional[TreeNode]]:
            if start > end:
                return [None]
            if (start, end) in memo:
                return memo[(start, end)]
            
            trees = []
            for root_val in range(start, end + 1):
                left_subtrees = build(start, root_val - 1)
                right_subtrees = build(root_val + 1, end)
                
                for left in left_subtrees:
                    for right in right_subtrees:
                        root = TreeNode(root_val, left, right)
                        trees.append(root)
            
            memo[(start, end)] = trees
            return trees

        return build(1, n)
