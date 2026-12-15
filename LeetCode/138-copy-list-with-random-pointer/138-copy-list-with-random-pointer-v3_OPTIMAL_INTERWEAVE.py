"""
# Definition for a Node.
"""


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def interweave_lists(self, head: Node | None) -> Node | None:
        current_node = head

        while current_node is not None:
            new_node = Node(x=current_node.val, next=current_node.next)
            current_node.next = new_node
            current_node = new_node.next

        return head

    def assign_random_links(self, head: Node | None) -> Node | None:
        current_node = head

        while current_node is not None:
            if current_node.random is not None:
                current_node.next.random = current_node.random.next
            current_node = current_node.next.next

        return current_node

    def get_separated_lists(self, head: Node | None) -> tuple[Node | None, Node | None]:
        old_list = head
        current_node = old_list

        if current_node is None:
            return None, None

        new_list = current_node.next
        new_node = new_list

        while current_node.next.next is not None:
            current_node.next = current_node.next.next
            new_node.next = new_node.next.next if new_node.next is not None else None
            current_node = current_node.next
            new_node = new_node.next

        return old_list, new_list

    def print_list(self, head):
        current_node = head

        while current_node is not None:
            print(f"({current_node.val}, random={id(current_node.random)}", end=" ")
            current_node = current_node.next
        print()

    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        self.interweave_lists(head)
        self.assign_random_links(head)
        _, new_list = self.get_separated_lists(head)
        # self.print_list(new_list)
        return new_list
