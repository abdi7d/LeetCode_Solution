from collections import defaultdict

class TimeMap:

    def __init__(self):
        # Maps key -> list of (timestamp, value) pairs
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        # Timestamps are strictly increasing, so appending keeps the list sorted
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        
        values = self.store[key]
        left, right = 0, len(values) - 1
        res = ""
        
        # Binary search for the largest timestamp <= target timestamp
        while left <= right:
            mid = (left + right) // 2
            if values[mid][0] <= timestamp:
                res = values[mid][1]  # Valid candidate; try to find a closer one on the right
                left = mid + 1
            else:
                right = mid - 1
                
        return res

