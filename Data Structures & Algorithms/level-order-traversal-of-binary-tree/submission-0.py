# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        self.res = [] 


        def bfs(root):
            queue = deque()

            if root:
                queue.append(root)
            
            while len(queue) > 0:
                level_array = []
                for i in range(len(queue)):
                    curr = queue.popleft()
                    if curr.left:
                        queue.append(curr.left)
                    if curr.right:
                        queue.append(curr.right)
                    level_array.append(curr.val)
                self.res.append(level_array)
            
        bfs(root)

        return self.res