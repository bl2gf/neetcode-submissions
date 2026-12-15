# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        runningList = []
        def dfs(node, runningList):
            if node is None:
                return
            left = dfs(node.left, runningList)
            runningList.append(node.val)
            right = dfs(node.right, runningList)
            return
        dfs(root, runningList)
        return runningList[(k-1)]