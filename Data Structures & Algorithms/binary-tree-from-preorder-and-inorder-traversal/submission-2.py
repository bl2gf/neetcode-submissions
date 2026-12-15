# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        l = 0
        r = len(inorder) - 1
        inOrderIndex = {}
        for i in range(len(inorder)):
            inOrderIndex[inorder[i]] = i

        self.counter = 0
        def makeTree(l, r):
            if l > r:
                return None
            # if r > len(preorder):
            #     return None

            root = TreeNode(preorder[self.counter])
            self.counter += 1
            rootInOrderIndex = inOrderIndex[root.val]
            root.left = makeTree(l, rootInOrderIndex - 1)
            root.right = makeTree(rootInOrderIndex + 1, r)
            return root
        return makeTree(l, r)

#         1
#     2       3
#   4   5   6   7
#    8

# 1 2 4 8 5 3 6 7   pre 

# 4 8 2 5 1 6 3 7   in

#         1
#     2
#   4   


