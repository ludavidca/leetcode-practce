# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        self.res = [[root.val]]

        queue = [root]
        
        while True:
            temp = []
            #iteration
            while queue:
                node = queue.pop(0)
                # print(node, bool(node.left), bool(node.right))
                if node.left:
                    temp.append(node.left)
                if node.right:
                    temp.append(node.right)
            queue = temp.copy()
            if temp:
                self.res.append(i.val for i in temp)
            
            if not queue:
                break
        
        return self.res
