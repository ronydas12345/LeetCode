"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        def connect_next(root):
            if not root: return None

            lvl = root
            while lvl.left:
                c = lvl
                while c:
                    c.left.next = c.right
                    if c.next:
                        c.right.next = c.next.left
                    c = c.next
                lvl = lvl.left
        
        connect_next(root)
        return root