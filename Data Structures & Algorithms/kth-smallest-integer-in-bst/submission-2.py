# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        h = 0
        ans = None

        def inOrder(root):
            nonlocal h, ans

            if not root or ans is not None:
                return

            inOrder(root.left)
            h += 1
            if h == k:
                ans = root.val
                return
            
            inOrder(root.right)


        inOrder(root)
        return ans

                

            