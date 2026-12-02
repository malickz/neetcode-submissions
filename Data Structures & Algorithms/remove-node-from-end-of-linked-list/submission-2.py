# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow = fast = head
        for i in range(n):
            fast = fast.next

        if fast is None:
            return head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next

        to_drop = slow.next
        slow.next = slow.next.next
        to_drop = None

        return head
