# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        n = set()
        
        def search(root):
            nonlocal n
            if not root: return False
            if (k - root.val) in n:
                return True
            n.add(root.val)
            return search(root.left) or search(root.right)
        
        return search(root)