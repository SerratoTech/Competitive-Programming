from collections import defaultdict


class UnionFind:
    def __init__(self):
        self.__parent: dict[int, int] = dict()
        self.__rank: dict[int, int] = dict()
        self.__total_nodes = 0
        self.__components = 0

    def set_node(self, node: int):
        if node not in self.__parent:
            self.__parent[node] = node
            self.__rank[node] = 1
            self.__total_nodes += 1
            self.__components += 1

    def get_components(self) -> int:
        return self.__components

    def find_parent(self, node) -> int:
        if self.__parent[node] == node:
            return node
        return self.find_parent(self.__parent[node])

    def union(self, node_a, node_b):
        parent_a = self.find_parent(node_a)
        parent_b = self.find_parent(node_b)

        if parent_a == parent_b:
            return

        if self.__rank[parent_b] > self.__rank[parent_a]:
            self.__rank[parent_b] += self.__rank[parent_a]
            self.__parent[parent_a] = parent_b
        else:
            self.__rank[parent_a] += self.__rank[parent_b]
            self.__parent[parent_b] = parent_a
        self.__components -= 1


class Solution:
    MOV_Y = [-1, 0, 1, 0]
    MOV_X = [0, 1, 0, -1]

    def in_bounds(self, y: int, x: int, m: int, n: int) -> bool:
        return 0 <= y < m and 0 <= x < n

    def cell_to_node(self, y: int, x: int, n: int) -> int:
        return y * n + x

    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        union_find = UnionFind()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    current_y, current_x = i, j
                    node_a = self.cell_to_node(current_y, current_x, n)
                    union_find.set_node(node_a)

                    for k in range(4):
                        adj_y = current_y + self.MOV_Y[k]
                        adj_x = current_x + self.MOV_X[k]
                        node_b = self.cell_to_node(adj_y, adj_x, n)

                        if (
                            self.in_bounds(adj_y, adj_x, m, n)
                            and grid[adj_y][adj_x] == "1"
                        ):
                            union_find.set_node(node_b)
                            union_find.union(node_a, node_b)

        return union_find.get_components()


def main():
    grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
    ]

    s = Solution()
    result = s.numIslands(grid)
    print(f"{result=}")


if __name__ == "__main__":
    main()
