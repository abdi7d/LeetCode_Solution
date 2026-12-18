class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: list[int], informTime: list[int]) -> int:

        subordinates = defaultdict(list)
        for emp_id, mgr_id in enumerate(manager):
            if mgr_id != -1:
                subordinates[mgr_id].append(emp_id)

        def dfs(emp_id: int) -> int:
            max_sub_time = 0
            for sub_id in subordinates[emp_id]:
                max_sub_time = max(max_sub_time, dfs(sub_id))
            return informTime[emp_id] + max_sub_time

        return dfs(headID)
