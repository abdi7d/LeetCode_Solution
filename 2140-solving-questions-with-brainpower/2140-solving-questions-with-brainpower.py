class Solution:
    def mostPoints(self, questions: list[list[int]]) -> int:
        n = len(questions)
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            points, brainpower = questions[i]
            next_idx = i + brainpower + 1
            solve_points = points + (dp[next_idx] if next_idx < n else 0)
            dp[i] = max(solve_points, dp[i + 1])

        return dp[0]
