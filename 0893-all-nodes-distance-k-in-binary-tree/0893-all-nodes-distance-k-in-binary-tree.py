# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        parent = {}

        def get_parents(root, p):
            if not root: return
            parent[root] = p
            get_parents(root.left, root)
            get_parents(root.right, root)
        
        get_parents(root, None)

        q = [(target, 0)]
        visited = {target}
        head = 0

        while head < len(q):
            c, d = q[head]

            if d == k:
                res = []
                for node, val in q[head:]:
                    res.append(node.val)
                return res
            
            head += 1

            for nxt in (c.left, c.right, parent[c]):
                if nxt and nxt not in visited:
                    visited.add(nxt)
                    q.append((nxt, d + 1))
        
        return []
