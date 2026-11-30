# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        pre_i = 0
        in_i = {val: i for i, val in enumerate(inorder)}
        root = TreeNode(preorder[0], None, None)

        def add(l, r):
            nonlocal pre_i
            if l > r: return None

            root_v = preorder[pre_i]
            pre_i += 1
            m = in_i[root_v]

            root = TreeNode(root_v, add(l, m - 1), add(m + 1, r))
            return root
        
        return add(0, len(inorder) - 1)