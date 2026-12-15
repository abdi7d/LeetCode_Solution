class Solution:
    def numDecodings(self, s: str) -> int:
        # An empty string or leading zero cannot be decoded
        if not s or s[0] == '0':
            return 0
        
        # prev2 = ways to decode up to i - 2
        # prev1 = ways to decode up to i - 1
        prev2, prev1 = 1, 1
        
        for i in range(1, len(s)):
            current = 0
            
            # 1. Check valid single-digit decode (1 to 9)
            if s[i] != '0':
                current += prev1
                
            # 2. Check valid two-digit decode (10 to 26)
            two_digit = int(s[i - 1 : i + 1])
            if 10 <= two_digit <= 26:
                current += prev2
                
            # Shift window forward
            prev2, prev1 = prev1, current
            
        return prev1
