class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        parent = {}

        def get_parents(node, p):
            if not node:
                return
            parent[node] = p
            get_parents(node.left, node)
            get_parents(node.right, node)

        get_parents(root, None)

        q = deque([target])
        visited = {target}
        level = 0

        while q:
            if level == k:
                break

            n1 = len(q)
            for _ in range(n1):
                c = q.popleft()
                for nxt in (c.left, c.right, parent[c]):
                    if nxt and nxt not in visited:
                        visited.add(nxt)
                        q.append(nxt)
            
            level += 1

        return [node.val for node in q]