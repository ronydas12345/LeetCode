# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def add(l, r):
            if l > r: return

            m = l + (r - l) // 2
            n = TreeNode(nums[m])

            n.left = add(l, m - 1)
            n.right = add(m + 1, r)
            return n
        
        return add(0, len(nums) - 1)
        