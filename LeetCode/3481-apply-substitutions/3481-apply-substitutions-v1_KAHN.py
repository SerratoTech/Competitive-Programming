from collections import defaultdict, deque
import re


class Solution:
    def applySubstitutions(self, replacements: List[List[str]], text: str) -> str:
        """
        text = "..."
        replacements = [
            ["A", "asdasd %B% %C%"]
            ["B", "asdasd %C%"]
        ]
        """
        n = len(replacements)  # nodes
        in_degree = [0] * n
        graph = [[] for _ in range(n)]
        node_to_idx_map: dict[str, int] = defaultdict(int)
        idx_to_node_map: dict[int, str] = defaultdict(str)
        placeholders_by_node: dict[str, list[str]] = defaultdict(list)
        order = []

        def get_placeholders(text: str) -> list[str]:
            matches = re.findall(r"%([A-Z])%", text)
            return matches

        # Build node index maps
        for i in range(n):
            key, value = replacements[i]
            # Mapping nodes to indexes
            node_to_idx_map[key] = i
            idx_to_node_map[i] = key

        # Build graph based on replacements as nodes,
        # placeholders as edges
        for source_node, source_node_value in replacements:
            source_node_idx = node_to_idx_map[source_node]

            placeholders = get_placeholders(source_node_value)
            placeholders_by_node[source_node].extend(placeholders)

            for dest_node in placeholders:
                dest_node_idx = node_to_idx_map[dest_node]
                graph[dest_node_idx].append(source_node_idx)
                in_degree[source_node_idx] += 1
                # print(f"{source_node=} {source_node_idx=} {dest_node=} {dest_node_idx=} {in_degree[dest_node_idx]=}")
        # print(f"{in_degree=}")

        q = deque(i for i in range(n) if in_degree[i] == 0)
        # print(f"{q=}")

        while q:
            current_node = q.popleft()
            order.append(current_node)
            # print(f"{current_node=}")

            for dest_node in graph[current_node]:
                in_degree[dest_node] -= 1

                if in_degree[dest_node] == 0:
                    q.append(dest_node)

        for source_node_idx in order:
            source_node, source_node_value = replacements[source_node_idx]

            for dest_node in placeholders_by_node[source_node]:
                dest_node_idx = node_to_idx_map[dest_node]
                _, dest_node_value = replacements[dest_node_idx]

                source_node_value = source_node_value.replace(
                    f"%{dest_node}%", dest_node_value
                )

            replacements[source_node_idx] = source_node, source_node_value
        # print(f"{order=}")

        for k, v in replacements:
            text = text.replace(f"%{k}%", v)

        return text
