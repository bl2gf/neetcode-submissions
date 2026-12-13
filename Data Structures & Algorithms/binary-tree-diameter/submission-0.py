# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    diameter = 0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameterRecursion(root)
        return self.diameter

    def diameterRecursion(self, root):
        if not root:
            return 0
        left = self.diameterRecursion(root.left)
        right = self.diameterRecursion(root.right)
        self.diameter = max(self.diameter, left + right)
        return 1 + max(left, right)