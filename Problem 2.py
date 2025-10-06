# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string."""
        def helper(node):
            if not node:
                return ["None"]
            return [str(node.val)] + helper(node.left) + helper(node.right)
        
        return ','.join(helper(root))

    def deserialize(self, data):
        """Decodes your encoded data to tree."""
        def helper(vals):
            val = vals.pop(0)
            if val == "None":
                return None
            node = TreeNode(int(val))
            node.left = helper(vals)
            node.right = helper(vals)
            return node
        
        vals = data.split(',')
        return helper(vals)

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.right.left = TreeNode(4)
root.right.right = TreeNode(5)

codec = Codec()
serialized = codec.serialize(root)
print("Serialized:", serialized)

deserialized_root = codec.deserialize(serialized)
print("Deserialization successful!")
