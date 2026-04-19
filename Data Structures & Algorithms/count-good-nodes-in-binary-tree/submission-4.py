# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.res = 0

        def dfs(root, rel_max):
            #exit case
            if not root:
                return

            #checks for maximum
            if root.val >= rel_max:
                self.res += 1
                cur_max = root.val
            else:
                cur_max = rel_max

            #downward recursion

            if root.left:
                dfs(root.left, cur_max)
            if root.right:
                dfs(root.right, cur_max)
        
        dfs(root, root.val)
        
        return self.res