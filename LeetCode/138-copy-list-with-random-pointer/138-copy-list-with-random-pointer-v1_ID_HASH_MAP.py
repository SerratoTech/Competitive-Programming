"""
# Definition for a Node.
"""


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    NO_REF = -1

    def get_node_to_idx_map(self, head: "Optional[Node]") -> dict[int, int]:
        n = 0
        current_node = head
        node_idx_map = dict()

        while current_node is not None:
            node_idx_map[id(current_node)] = n
            n += 1
            current_node = current_node.next

        return node_idx_map

    def get_random_pointer_map(
        self, head: "Optional[Node]", node_idx_map: dict[int, int]
    ) -> dict[int, int]:
        n = 0
        current_node = head
        random_pointer_map: dict[int, int] = dict()

        while current_node is not None:
            random_idx = self.NO_REF

            if current_node.random is not None:
                random_idx = node_idx_map[id(current_node.random)]
                random_pointer_map[n] = random_idx

            n += 1
            current_node = current_node.next

        return random_pointer_map

    def clone_list(self, head: "Optional[Node]") -> Node | None:
        new_list = None
        current_node = head
        n = 0

        while current_node is not None:
            new_node = Node(x=current_node.val)

            if n == 0:
                new_list = new_node
                prev = new_node
            else:
                prev.next = new_node
                prev = new_node
            n += 1
            current_node = current_node.next

        return new_list

    def get_idx_to_node_map(self, head: Node | None) -> dict[int, Node | None]:
        n = 0
        current_node = head
        idx_node_map: dict[int, Node | None] = dict()

        while current_node is not None:
            idx_node_map[n] = current_node
            n += 1
            current_node = current_node.next

        return idx_node_map

    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        node_idx_map = self.get_node_to_idx_map(head)
        random_pointer_map: list[int] = self.get_random_pointer_map(head, node_idx_map)
        cloned_list: Node | None = self.clone_list(head)
        idx_node_map = self.get_idx_to_node_map(cloned_list)

        for node_idx, random_pointer_idx in random_pointer_map.items():
            idx_node_map[node_idx].random = idx_node_map[random_pointer_idx]

        return cloned_list
