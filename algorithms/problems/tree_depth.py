class TreeNode:
    """a node in a binary tree"""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def tree_depth(node):
    """return the depth (height) of a binary tree"""
    if node is None:
        return 0
    left_depth = tree_depth(node.left)
    right_depth = tree_depth(node.right)
    return 1 + max(left_depth, right_depth)


root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
assert tree_depth(root) == 3
assert tree_depth(TreeNode(1)) == 1
assert tree_depth(None) == 0
chain = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))
assert tree_depth(chain) == 3
print("ok")