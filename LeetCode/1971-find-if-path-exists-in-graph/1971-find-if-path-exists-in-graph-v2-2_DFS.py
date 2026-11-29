from typing import List, DefaultDict
from collections import defaultdict

class Solution:
    def build_adjacency_list(self, n: int, edges: List[List[int]]):
        adj_list = defaultdict(list)
        for src_node, dst_node in edges:
            adj_list[src_node].append(dst_node)
            adj_list[dst_node].append(src_node)
        return adj_list

    def dfs(self, adj_list: DefaultDict[int, list[int]], visited: set, source: int, destination: int) -> bool:
        if source == destination:
            return True

        visited.add(source)
        
        for next_node in adj_list[source]:
            if not next_node in visited:
                if self.dfs(adj_list, visited, next_node, destination):
                    return True
        return False

    def validPath(self, n: int, edges: List[List[int]], source: int, destination: int) -> bool:
        adj_list = self.build_adjacency_list(n, edges)
        visited = set()
        return self.dfs(adj_list, visited, source, destination)

def main():
    solution = Solution()

    ans = solution.validPath(n=3, edges=[[0,1],[1,2],[2,0]], source=0, destination=2)
    print(f"validPath = {ans}.")

    ans = solution.validPath(n=6, edges=[[0,1],[0,2],[3,5],[5,4],[4,3]], source=0, destination=5)
    print(f"validPath = {ans}.")

    ans = solution.validPath(n=5, edges=[[0,4]], source=0, destination=4)
    print(f"validPath = {ans}.")

if __name__ == '__main__':
    main()