from typing import List
from collections import deque

class Solution:
    def build_adjacency_list(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        adjacency_list = [[] for _ in range(n)]
        for src_node, dst_node in edges:
            adjacency_list[src_node].append(dst_node)
            adjacency_list[dst_node].append(src_node)
        return adjacency_list

    def validPath(self, n: int, edges: List[List[int]], source: int, destination: int) -> bool:
        if n <= 1:
            return True

        adjacency_list = self.build_adjacency_list(n, edges)

        deq = deque([source])
        visited = [False] * n
        visited[source] = True

        while deq:
            current_node = deq.popleft()

            if current_node == destination:
                return True

            for next_node in adjacency_list[current_node]:
                if not visited[next_node]:
                    visited[next_node] = True
                    deq.append(next_node)
        return False

def main():
    solution = Solution()

    ans = solution.validPath(n=3, edges=[[0,1],[1,2],[2,0]], source=0, destination=2)
    print(f"validPath = {ans}.")

    ans = solution.validPath(n=6, edges=[[0,1],[0,2],[3,5],[5,4],[4,3]], source=0, destination=5)
    print(f"validPath = {ans}.")

if __name__ == '__main__':
    main()