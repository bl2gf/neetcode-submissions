# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node):
            if node is None:
                return [float('inf'), float('-inf'), True]
            left = dfs(node.left) 
            right = dfs(node.right) 
            newLowest = min(node.val, right[0], left[0]) 
            newHighest = max(node.val, left[1], right[1])
            if right == [float('inf'), float('-inf'), True]:
                newLowest = min(newLowest, left[0])
                newHighest = max(newHighest, left[1])
            if left == [float('inf'), float('-inf'), True]:
                newLowest = min(newLowest, right[0])
                newHighest = max(newHighest, right[1])
            ret = [newLowest, newHighest, False]

            if node.val > left[1] and node.val < right[0] and left[2] and right[2]:
                ret[2] = True
            if node.val == 6:
                print("ret ", ret)
                print("right,", right)
                print("left,", left)

            return ret
        return dfs(root)[2]

        # return back the highest of the subtree of left
        #return back the lowest of the subtree of right
        #ensure node is > highest of subtree left
        # ensure node is < lowest of subtree of right