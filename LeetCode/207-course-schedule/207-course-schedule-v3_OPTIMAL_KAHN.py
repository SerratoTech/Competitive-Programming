from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph: list[list[int]] = [[] for _ in range(numCourses)]
        in_degree: list[int] = [0] * numCourses

        for a, b in prerequisites:
            graph[b].append(a)
            in_degree[a] += 1

        def kahn(n: int) -> bool:
            nodes_taken = 0
            q = deque(node for node in range(n) if in_degree[node] == 0)

            while q:
                node = q.popleft()
                nodes_taken += 1

                for next_node in graph[node]:
                    in_degree[next_node] -= 1

                    if in_degree[next_node] == 0:
                        q.append(next_node)

            return nodes_taken == n

        return kahn(numCourses)
