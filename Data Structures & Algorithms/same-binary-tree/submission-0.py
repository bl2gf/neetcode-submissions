# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        def dfs(n1, n2):

            if n1 is None and n2 is None:
                return True
            if n1 is None and n2 is not None:
                return False
            if n1 is not None and n2 is None:
                return False
            left = dfs(n1.left, n2.left)
            right = dfs(n1.right, n2.right)
            if left and right and n1.val == n2.val:
                return True
            else:
                return False
        return dfs(p, q)