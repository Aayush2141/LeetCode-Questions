# Last updated: 28/12/2026, 21:33:44
1class Solution:
2    def generateParenthesis(self, n: int) -> list[str]:
3        res: list[str] = []
4        path: list[str] = []
5
6        def backtrack(open_count: int, close_count: int) -> None:
7            if len(path) == 2 * n:
8                res.append("".join(path))
9                return
10
11            if open_count < n:
12                path.append("(")
13                backtrack(open_count + 1, close_count)
14                path.pop()
15
16            if close_count < open_count:
17                path.append(")")
18                backtrack(open_count, close_count + 1)
19                path.pop()
20
21        backtrack(0, 0)
22        return res