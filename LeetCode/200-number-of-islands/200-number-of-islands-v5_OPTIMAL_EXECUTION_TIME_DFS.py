class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        islands = 0

        for i in range(m):
            row = grid[i]
            base = i * n
            for j in range(n):
                if row[j] != "1":
                    continue

                # New component: sink land to '0' so each cell is processed once.
                islands += 1
                row[j] = "0"
                # Encode (y, x) as y * n + x to avoid per-cell tuple allocations.
                stack = [base + j]

                while stack:
                    idx = stack.pop()
                    y, x = divmod(idx, n)

                    if y and grid[y - 1][x] == "1":
                        grid[y - 1][x] = "0"
                        stack.append(idx - n)
                    if x + 1 < n and grid[y][x + 1] == "1":
                        grid[y][x + 1] = "0"
                        stack.append(idx + 1)
                    if y + 1 < m and grid[y + 1][x] == "1":
                        grid[y + 1][x] = "0"
                        stack.append(idx + n)
                    if x and grid[y][x - 1] == "1":
                        grid[y][x - 1] = "0"
                        stack.append(idx - 1)

        return islands
