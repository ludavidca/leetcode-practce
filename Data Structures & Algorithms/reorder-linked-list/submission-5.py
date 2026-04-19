# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dummy = head
        slow, fast = head, head.next

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            print(slow.next.val)

        snd = slow.next
        prev = slow.next = None

        while snd:
            tmp = snd.next
            snd.next = prev
            prev = snd
            snd = tmp
        
        snd = prev 

        while head and snd:
            t1 = head.next
            head.next = snd

            t2 = snd.next            
            snd.next = t1

            head, snd = t1, t2
        

