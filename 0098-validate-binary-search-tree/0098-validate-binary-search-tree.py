# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(root, mn, mx):
            if not root: return True
            if not (mn < root.val < mx): return False

            l = dfs(root.left, mn, root.val)
            r = dfs(root.right, root.val, mx)
            return l and r

        return dfs(root, -10**10, 10**10)