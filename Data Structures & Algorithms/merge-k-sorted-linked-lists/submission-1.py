# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        minheap = []
        for i, l in enumerate(lists):
            if l:
                minheap.append([l.val, i, l])
        heapq.heapify(minheap)
        dummy = ListNode()
        curr = dummy

        while minheap:
            _, i, node = heapq.heappop(minheap)

            curr.next = node
            curr = curr.next

            if node.next:
                heapq.heappush(minheap, [node.next.val, i, node.next])
        

        return dummy.next