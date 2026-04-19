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

        levels = [[root.val]]
        
        q = [root]

        while True:
            if not q:
                break

            temp = []
            while q:
                item = q.pop(0)
                if item.left:
                    temp.append(item.left)
                if item.right:
                    temp.append(item.right)
            if temp:
                levels.append([i.val for i in temp])
            q = temp.copy()
        #array filtering + returning
        print(levels)
        return [l[-1] for l in levels]