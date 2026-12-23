# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        def reverse(h):
            prev = None
            while h:
                h.next, prev, h = prev, h, h.next
            return prev

        dummy = ListNode(0, reverse(head))
        curr = dummy
        for _ in range(n - 1):       
            curr = curr.next
        curr.next = curr.next.next
        return reverse(dummy.next)
