# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(root, highestOnPath):
            count = 0
            if root is None:
                return 0
            if root.val >= highestOnPath:
                count+=1
                print(root.val)
            highestOnPath = max(highestOnPath, root.val)

            count += dfs(root.left, highestOnPath)
            count += dfs(root.right, highestOnPath)
            return count

        return dfs(root, float('-inf'))

# -1, 5, 2, 3, 3
#                              -1
#                 5                                 -2
#         4              4                   2                      -2
#                     -4                  -2     3                            -2
#                 0                   -1       -3                         -4      -3
#               3                                                                 3  -3