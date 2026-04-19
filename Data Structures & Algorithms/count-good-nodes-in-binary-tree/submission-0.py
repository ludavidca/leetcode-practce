# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.res = 0
        self.maximum = root.val

        def checkmax(node: TreeNode, prev_max):
            if not node:
                return
            if node.val >= prev_max:
                self.res += 1
                print(node.val)
            
            checkmax(node.left, max(node.val, prev_max))
            checkmax(node.right, max(node.val, prev_max))
        
        checkmax(root, -float('inf'))

        return self.res