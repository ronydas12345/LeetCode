# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        flat_bt = []
        q = collections.deque([root])
        while q:
            node = q.pop()
            if node:
                flat_bt.append(str(node.val))
                q.appendleft(node.left)
                q.appendleft(node.right)
            else:
                # empty string means test for a non-null node is simply flat_bt[i]
                flat_bt.append('')
        print(flat_bt)
        return ','.join(flat_bt)

    def deserialize(self, data):
        if not data:
            return
        flat_bt = data.split(',')
        ans = TreeNode(flat_bt[0])
        q = collections.deque([ans])
        i = 1

        while q:
            node = q.pop()
            if i < len(flat_bt) and flat_bt[i]:
                node.left = TreeNode(int(flat_bt[i]))
                q.appendleft(node.left)
            i += 1
            if i < len(flat_bt) and flat_bt[i]:
                node.right = TreeNode(int(flat_bt[i]))
                q.appendleft(node.right)
            i += 1
        return ans

        dfs(root)
        print(str(res))
        return str(res)
        


# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))