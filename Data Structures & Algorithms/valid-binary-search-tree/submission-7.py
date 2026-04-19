# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def isValid(root, rel_min, rel_max):
            if not root:
                return True
            if rel_min < root.val < rel_max:
                if root.left:
                    c1 = isValid(root.left, rel_min, root.val)
                else:
                    c1 = True
                if root.right:
                    c2 = isValid(root.right, root.val, rel_max)
                else:
                    c2 = True
                return c1 and c2
            else:
                return False
        
        return isValid(root, float('-inf'), float('inf'))