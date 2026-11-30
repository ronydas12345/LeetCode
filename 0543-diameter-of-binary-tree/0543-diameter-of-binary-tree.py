# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        dia = 0

        def dfs(root):
            nonlocal dia
            if not root: return 0
            l = dfs(root.left)
            r = dfs(root.right)
            dia = max(dia, l + r)
            return max(l, r) + 1

        dfs(root)
        return dia