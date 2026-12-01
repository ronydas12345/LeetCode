# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        """c = root
        while c:
            if c.left:
                pre = c.left
                while pre.right:
                    pre = pre.right
                pre.right = c.right
                c.right = c.left
                c.left = None
            c = c.right
        return c"""

        if not root: return None

        self.flatten(root.left)
        self.flatten(root.right)

        if root.left:
            c = root.left
            while c.right:
                c = c.right
            c.right = root.right
            root.right = root.left
            root.left = None

