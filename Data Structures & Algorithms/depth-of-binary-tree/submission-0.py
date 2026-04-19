# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        res = 0

        def inorder(root, length):
            nonlocal res
            if not root:
                return
            if not root.left and not root.right:
                res = max(length, res)
    
            inorder(root.left, length + 1)
            inorder(root.right, length + 1)
        
        inorder(root, 1)

        return res
