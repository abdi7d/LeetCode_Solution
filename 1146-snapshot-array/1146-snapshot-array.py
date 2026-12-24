import bisect

class SnapshotArray:

    def __init__(self, length: int):
        # Each index stores a list of [snap_id, val] pairs
        self.history = [[[0, 0]] for _ in range(length)]
        self.snap_id = 0

    def set(self, index: int, val: int) -> None:
        # Overwrite if updated multiple times within the same snapshot
        if self.history[index][-1][0] == self.snap_id:
            self.history[index][-1][1] = val
        else:
            self.history[index].append([self.snap_id, val])

    def snap(self) -> int:
        self.snap_id += 1
        return self.snap_id - 1

    def get(self, index: int, snap_id: int) -> int:
        # Find the first entry with a snap_id strictly greater than target
        # Using float('inf') ensures we step past all pairs with the target snap_id
        idx = bisect.bisect_right(self.history[index], [snap_id, float('inf')]) - 1
        return self.history[index][idx][1]
