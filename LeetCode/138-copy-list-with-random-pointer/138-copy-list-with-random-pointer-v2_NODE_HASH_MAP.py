"""
# Definition for a Node.
"""


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def get_old_to_new_map(self, head: Node | None) -> dict[Node, Node]:
        old_to_new_map: dict[Node, Node] = dict()
        current_node = head

        while current_node is not None:
            new_node = Node(x=current_node.val)
            old_to_new_map[current_node] = new_node
            current_node = current_node.next

        return old_to_new_map

    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        if head is None:
            return None

        old_to_new_map = self.get_old_to_new_map(head)
        current_node = head

        while current_node is not None:
            old_to_new_map[current_node].next = old_to_new_map.get(current_node.next)
            old_to_new_map[current_node].random = old_to_new_map.get(
                current_node.random
            )
            current_node = current_node.next

        return old_to_new_map[head]
