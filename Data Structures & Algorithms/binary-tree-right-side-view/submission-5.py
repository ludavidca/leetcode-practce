# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root: 
            return []

        levels = []
        
        q = [root]

        while q:
            temp = []
            for _ in range(len(q)):
                item = q.pop(0)
                temp.append(item)
                if item.left:
                    q.append(item.left)
                if item.right:
                    q.append(item.right)
            if temp:
                levels.append([i.val for i in temp])

        return [l[-1] for l in levels]