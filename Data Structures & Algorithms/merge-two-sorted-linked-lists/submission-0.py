# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        curr = dummy

        if list1 is None:
            return list2
        if list2 is None:
            return list1
        
        while list1 and list2:
            new_node = ListNode()
            curr.next = new_node
            if list1.val <= list2.val:
                new_node.val = list1.val
                list1 = list1.next
            else:
                new_node.val = list2.val
                list2 = list2.next
            
            curr = curr.next
        while list1:
            new_node = ListNode()
            curr.next = new_node
            new_node.val = list1.val
            list1 = list1.next
            curr = curr.next
        while list2:
            new_node = ListNode()
            curr.next = new_node
            new_node.val = list2.val
            list2 = list2.next
            curr = curr.next
        

        return dummy.next