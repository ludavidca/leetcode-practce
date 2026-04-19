# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        def recursive_analysis(node, cur_level):
            if not node:
                return cur_level
            else:
                return max(recursive_analysis(node.left, cur_level+1), recursive_analysis(node.right, cur_level+1))
            
        return recursive_analysis(root, 0)