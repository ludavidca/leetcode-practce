# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        out = []
        
        if root == None:
            return out
        
        left_order = self.levelOrder(root.left)
        right_order = self.levelOrder(root.right)

        out = [[root.val]]

        for i in range(len(left_order)):
            out = out + [left_order[i]]

        
        for i in range(len(right_order)):
            if(i>=(len(out)-1)):
                out = out + [right_order[i]]
            else:
                out[i+1] = out[i+1] + right_order[i]

        return out
        

        