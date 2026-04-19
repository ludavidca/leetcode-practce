"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        mem = {None: None}

        cur = head

        while cur:
            c = Node(cur.val)
            mem[cur] = c
            cur = cur.next
        
        cur = head

        while cur:
            c = mem[cur]
            c.next = mem[cur.next]
            c.random = mem[cur.random]
            cur = cur.next
        
        return mem[head]