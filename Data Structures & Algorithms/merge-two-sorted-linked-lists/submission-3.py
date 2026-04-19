# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return None
        elif not list1:
            return list2
        elif not list2:
            return list1
                
        if list1.val > list2.val:
            cur = list2
            list2 = list2.next
        else:
            cur = list1
            list1 = list1.next

        head = cur

        while list1 and list2:
            #continuously look in list1 or list 2 which one is smaller, than add to the list
            if list1.val > list2.val:
                cur.next = list2
                list2 = list2.next
            else:
                cur.next = list1
                list1 = list1.next
            cur = cur.next
        
        if list1:
            cur.next = list1
        elif list2:
            cur.next = list2

        return head