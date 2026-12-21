from collections import defaultdict


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph: list[list[int]] = [[] for _ in range(numCourses)]
        vis: list[int] = [0 for _ in range(numCourses)]

        for a, b in prerequisites:
            graph[b].append(a)

        def dfs(node: int) -> bool:
            vis[node] = 1

            for next_node in graph[node]:
                if vis[next_node] == 1:
                    return False

                if vis[next_node] == 0 and not dfs(next_node):
                    return False

            vis[node] = 2
            return True

        for node in range(numCourses):
            if not vis[node] and not dfs(node):
                return False

        return True
