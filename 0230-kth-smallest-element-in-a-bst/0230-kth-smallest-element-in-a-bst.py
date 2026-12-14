# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        i, res = k, None


        def search(root):
            nonlocal i, res
            if not root: return

            search(root.left)

            if res is not None: return
            i -= 1
            if i == 0:
                res = root.val
                return

            search(root.right)
        
        search(root)
        return res