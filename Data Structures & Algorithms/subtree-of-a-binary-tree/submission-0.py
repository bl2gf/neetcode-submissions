# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None and subRoot is None:
            return True
        def dfs(root, subroot):
            if root is None and subroot is None:
                return True
            if subroot and root is None:
                return False
            if subroot is None and root:
                return False
            left = dfs(root.left, subroot.left)
            right = dfs(root.right, subroot.right)
            if root.val == subroot.val and left and right:
                return True
            else:
                return False
        
        queue = deque()
        queue.append(root)
        while (len(queue) > 0):
            for i in range(len(queue)):
                node = queue.popleft()
                if node.val == subRoot.val:
                    # print("checking ", node.val, subRoot.val)
                    if dfs(node, subRoot):
                        return True
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return False