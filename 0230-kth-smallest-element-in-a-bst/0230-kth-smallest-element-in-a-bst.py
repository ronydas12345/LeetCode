# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        n = []

        def dfs(root):
            nonlocal n
            if not root: return

            dfs(root.left)
            n.append(root.val)
            dfs(root.right)
        
        dfs(root)
        return n[k - 1]