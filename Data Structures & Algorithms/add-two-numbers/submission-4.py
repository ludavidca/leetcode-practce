# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        first_num = l1.val + l2.val
        carryover = first_num // 10
        first = res = ListNode(first_num % 10)
        l1, l2 = l1.next, l2.next

        while l1 or l2:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            next_sum = v1 + v2 + carryover
            carryover = next_sum // 10
            res.next = ListNode(next_sum % 10)
            res = res.next
            l1, l2 = l1.next if l1 else None, l2.next if l2 else None
            
        
        if carryover > 0:
            res.next = ListNode(carryover)
        
        return first