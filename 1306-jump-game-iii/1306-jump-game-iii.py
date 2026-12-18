class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        n = len(arr)
        visited = set()

        def dfs(i: int) -> bool:
            if i < 0 or i >= n or i in visited:
                return False
            if arr[i] == 0:
                return True

            visited.add(i)
            jump = arr[i]
            return dfs(i + jump) or dfs(i - jump)

        return dfs(start)
