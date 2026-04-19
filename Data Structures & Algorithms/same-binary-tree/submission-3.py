# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.p_array = []
        self.q_array = []
        
        def preorder(node, array):
            if not node:
                array.append(None)
                return
            
            array.append(node.val)
            preorder(node.left, array)
            preorder(node.right, array)
        
        preorder(p, self.p_array)
        preorder(q, self.q_array)

        print(self.p_array, self.q_array)

        return self.p_array == self.q_array