# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        def reorder(node):
            if node.left:
                reorder(node.left)
            if node.right:
                reorder(node.right)
            
            if node.left or node.right:
                temp = node.left
                node.left = node.right
                node.right = temp
        
        reorder(root)

        return root