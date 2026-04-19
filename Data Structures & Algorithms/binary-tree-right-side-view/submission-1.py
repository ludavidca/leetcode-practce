# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        queue = deque()
        self.res = []

        if root:
            queue.append(root)
            self.res.append([root.val])

        while len(queue) > 0:
            level_array = []
            for i in range(len(queue)):
                curr = queue.popleft()
                if curr.left:
                    queue.append(curr.left)
                    level_array.append(curr.left.val)
                if curr.right:
                    queue.append(curr.right)
                    level_array.append(curr.right.val)
            self.res.append(level_array)
        

        return [x[-1] for x in self.res[:-1]]