# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        def dfs(root_a: TreeNode | None, root_b: TreeNode | None) -> bool:
            if root_a is None or root_b is None:
                return root_a == root_b

            if root_a.val != root_b.val:
                return False

            is_left_same = dfs(root_a.left, root_b.left)
            is_right_same = dfs(root_a.right, root_b.right)

            return is_left_same and is_right_same

        return dfs(p, q)
