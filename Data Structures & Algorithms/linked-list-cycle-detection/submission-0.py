# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = []

        while head.next:
            if head.val not in seen:
                seen.append(head.val)
            else:
                return True
            head = head.next
        return  False