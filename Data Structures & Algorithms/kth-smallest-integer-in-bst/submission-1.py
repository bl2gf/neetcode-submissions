# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        def dfs(node, count, k):
            if node is None:
                return count, None

            count, left_val = dfs(node.left, count, k)
            if left_val is not None:
                return count, left_val

            count += 1
            if count == k:
                return count, node.val

            return dfs(node.right, count, k)
        return dfs(root, 0, k)[1]