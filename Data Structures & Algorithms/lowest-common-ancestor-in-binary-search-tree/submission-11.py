# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    eligibleNodes = []
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        def dfs(root, p, q):
            
            if root == None:
                return ""
            left = dfs(root.left, p, q)
            right = dfs(root.right, p, q)

            s = ""
            if root.val == p.val or left == "p" or right == "p":
                print("found p", root.val)
                s += "p"
            if root.val == q.val or left == "q" or right == "q":
                print("found q", root.val)
                s += "q"


            if s == "pq":
                print("adding ", root.val)
                self.eligibleNodes.append(root)
            
            return s
        self.eligibleNodes = []
        dfs(root, p, q)
        print(self.eligibleNodes)
        return self.eligibleNodes[0]