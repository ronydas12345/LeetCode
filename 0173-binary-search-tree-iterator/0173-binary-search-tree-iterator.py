# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.s = []
        self.l_push(root)

    def next(self) -> int:
        n = self.s.pop()
        if n.right: self.l_push(n.right)
        return n.val
        

    def hasNext(self) -> bool: return len(self.s) > 0

    
    def l_push(self, n):
        while n:
            self.s.append(n)
            n = n.left


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()