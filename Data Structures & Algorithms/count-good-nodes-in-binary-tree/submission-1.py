# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
    

        def dfs(root, maxV):

            if not root:
                return 0

            good = 1 if root.val >= maxV else 0
            maxV = max(maxV, root.val)

            return good + dfs(root.left, maxV) + dfs(root.right,maxV)

        
        return dfs(root, root.val)
            
