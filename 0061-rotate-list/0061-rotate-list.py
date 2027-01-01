# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:

        if not head or not head.next:
            return head

        # Find the length and tail
        length = 1
        tail = head

        while tail.next:
            tail = tail.next
            length += 1

        # Optimize rotation
        k = k % length

        if k == 0:
            return head

        # Make the list circular
        tail.next = head

        # Find the new tail
        steps = length - k
        new_tail = head

        for _ in range(steps - 1):
            new_tail = new_tail.next

        # Find the new head
        new_head = new_tail.next

        # Break the circular list
        new_tail.next = None

        return new_head