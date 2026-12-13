class Solution:
    def numTrees(self, n: int) -> int:
        # dp[i] stores the number of unique BSTs with i nodes
        dp = [0] * (n + 1)
        
        # Base cases: an empty tree (0 nodes) and a 1-node tree each have 1 valid structure
        dp[0] = 1
        dp[1] = 1
        
        # Build the dp table from 2 up to n nodes
        for nodes in range(2, n + 1):
            for root in range(1, nodes + 1):
                left_nodes = root - 1
                right_nodes = nodes - root
                dp[nodes] += dp[left_nodes] * dp[right_nodes]
                
        return dp[n]
