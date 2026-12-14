# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse_list(self, head: Optional[ListNode]):
        if not head or not head.next:
            return head
        
        new_head = self.reverse_list(head.next)
        head.next.next = head
        head.next = None
        return new_head
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            kth = self.get_kth(group_prev, k)
            if not kth:
                break
            # 1. Save boundaries and snip the k-group from the rest of the list
            group_start = group_prev.next
            group_next = kth.next
            kth.next = None
            # 2. Reverse the isolated segment (kth becomes the new head, group_start becomes the new tail)
            new_group_head = self.reverse_list(group_start)

            # 3. Reconnect both ends
            group_prev.next = new_group_head
            group_start.next = group_next

            # 4. Advance group_prev to the end of this reversed group
            group_prev = group_start

        return dummy.next

    def get_kth(self, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr
