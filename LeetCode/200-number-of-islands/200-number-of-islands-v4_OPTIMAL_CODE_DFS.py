class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        # 4-connected neighbors: up, right, down, left.
        directions = ((-1, 0), (0, 1), (1, 0), (0, -1))
        islands = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] != "1":
                    continue

                # First unvisited land cell of a new component.
                islands += 1
                stack = [(i, j)]
                grid[i][j] = "0"  # Mark on push so each land cell is stacked once.

                while stack:
                    y, x = stack.pop()
                    for dy, dx in directions:
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < m and 0 <= nx < n and grid[ny][nx] == "1":
                            grid[ny][nx] = "0"
                            stack.append((ny, nx))

        return islands
