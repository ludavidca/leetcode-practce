# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = res = ListNode(0, None)
        carry = False

        while l1 or l2 or carry:
            val1, val2 = l1.val if l1 else 0, l2.val if l2 else 0
            
            total = val1 + val2 + int(carry)
            if total >= 10:
                carry = True
                total = total - 10
            else:
                carry = False
            dummy.next = ListNode(total, None)
            dummy = dummy.next
            
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        
        return res.next