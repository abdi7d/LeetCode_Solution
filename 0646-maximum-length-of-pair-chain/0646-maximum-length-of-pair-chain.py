class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort(key=lambda x: x[1])
        chain_len = 0
        prev_end = float("-inf")

        for start, end in pairs:
            if start > prev_end:
                chain_len += 1
                prev_end = end

        return chain_len
