from typing import List

class Solution:
    def find_parent(self, parent: list, node: int) -> int:
        if parent[node] != node:
            parent[node] = self.find_parent(parent, parent[node])
        return parent[node]

    def union(self, parent, rank, node_x: int, node_y):
        root_x = self.find_parent(parent, node_x)
        root_y = self.find_parent(parent, node_y)

        if root_x == root_y:
            return

        if rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
            rank[root_x] += rank[root_y]
            return

        parent[root_x] = root_y
        rank[root_y] += rank[root_x]

    def validPath(self, n: int, edges: List[List[int]], source: int, destination: int) -> bool:
        parent = [i for i in range(n)]
        rank = [1 for _ in range(n)]

        for node_x, node_y in edges:
            self.union(parent, rank, node_x, node_y)

        return self.find_parent(parent, source) == self.find_parent(parent, destination)
        

def main():
    solution = Solution()

    # ans = solution.validPath(n=3, edges=[[0,1],[1,2],[2,0]], source=0, destination=2)
    # print(f"validPath = {ans}.")

    # ans = solution.validPath(n=6, edges=[[0,1],[0,2],[3,5],[5,4],[4,3]], source=0, destination=5)
    # print(f"validPath = {ans}.")

    # ans = solution.validPath(n=5, edges=[[0,4]], source=0, destination=4)
    # print(f"validPath = {ans}.")

    ans = solution.validPath(n=10, edges=[[4,3],[1,4],[4,8],[1,7],[6,4],[4,2],[7,4],[4,0],[0,9],[5,4]], source=5, destination=9)
    print(f"validPath = {ans}.")

if __name__ == '__main__':
    main()