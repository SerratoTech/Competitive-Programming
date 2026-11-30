from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def __repr__(self) -> str:
        def kind(node: "TreeNode | None") -> str:
            return "None" if node is None else "TreeNode"

        return (
            f"{super().__repr__()}"
            f"(val={self.val!r}, left={kind(self.left)}, right={kind(self.right)})"
        )

class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        depth, queue = 0, deque([root])

        while queue:
            depth += 1

            n = len(queue)
            for _ in range(n):
                current_node = queue.popleft()
                
                if current_node.left is not None:
                    queue.append(current_node.left)
                
                if current_node.right is not None:
                    queue.append(current_node.right)

        return depth

def build_binary_tree_from_roots(roots: list[int | None], n: int, idx = 0) -> TreeNode | None:
    binary_tree : TreeNode | None = None

    if idx < n:
        binary_tree = TreeNode(roots[idx])
    
    left_idx = idx * 2 + 1
    
    if left_idx < n:
        left_binary_tree : TreeNode | None = build_binary_tree_from_roots(roots, n, left_idx)
        binary_tree.left = left_binary_tree

    right_idx = idx * 2 + 2
    
    if right_idx < n:
        right_binary_tree : TreeNode | None = build_binary_tree_from_roots(roots, n, right_idx)
        binary_tree.right = right_binary_tree

    return binary_tree

def traverse_binary_tree(binary_tree : TreeNode | None):
    print(binary_tree)

    if binary_tree.left is not None:
        traverse_binary_tree(binary_tree.left)
    
    if binary_tree.right is not None:
        traverse_binary_tree(binary_tree.right)

def first_test():
    print("Test #1:\n")

    roots = [3, 9, 20, None, None, 15, 7]
    print(f"{roots=}\n")

    binary_tree : TreeNode | None = build_binary_tree_from_roots(roots=roots, n=len(roots))
    traverse_binary_tree(binary_tree)
    print()

    solution = Solution()
    result = solution.maxDepth(binary_tree)

    print(f"{result=}")
    print()

def second_test():
    print("Test #2:\n")

    roots = [1, None, 2]
    print(f"{roots=}\n")

    binary_tree : TreeNode | None = build_binary_tree_from_roots(roots=roots, n=len(roots))
    traverse_binary_tree(binary_tree)
    print()

    solution = Solution()
    result = solution.maxDepth(binary_tree)

    print(f"{result=}")

def main():
    first_test()
    second_test()

if __name__ == "__main__":
    main()