class TreeNode:
    """a node in a binary tree"""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def inorder_traversal(root):
    """return the inorder traversal of a binary tree"""
    result = []
    def helper(node):
        if node is None:
            return
        helper(node.left)
        result.append(node.val)
        helper(node.right)
    helper(root)
    return result


root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
assert inorder_traversal(root) == [4, 2, 1, 3]
assert inorder_traversal(None) == []
assert inorder_traversal(TreeNode(1)) == [1]
print("ok")