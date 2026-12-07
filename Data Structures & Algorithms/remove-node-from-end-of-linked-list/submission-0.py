# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length=0
        node = head
        while node:
            node = node.next
            length +=1
        target = length - n
        if target == 0:
            return head.next
        node = head
        for i in range(target-1):
            node = node.next
        toDelete = node.next
        newNext = toDelete.next
        node.next = newNext
        return head