# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        t = head
        sz = 0
        while t:
            sz += 1
            t = t.next
        
        real_n = sz - n

        cnt = 0
        prev, cur = None, head

        while cnt < real_n:
            cnt += 1
            prev = cur
            cur = cur.next
        
        if not prev:
            return head.next
        elif not cur.next:
            prev.next = None
        else:
            prev.next = cur.next

        
        return head




