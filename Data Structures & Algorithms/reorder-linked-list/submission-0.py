# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        l1 = head
        l2 = head
        while l2 and l2.next:
            l1 = l1.next
            l2 = l2.next.next
        
        previousNode = None
        node = l1
        while node:
            temp = node.next
            node.next = previousNode
            previousNode = node
            node = temp
        n2 = previousNode
        n1 = head
        while n2 and n1 != n2:
            temp = n1.next
            n1.next = n2
            n1 = n2
            n2 = temp
        return None
# n1 = 2 -> 4
# n2 = 8 -> 6
# n1 = 2
# n2 = 8

# temp = 4
# 2 -> 8
# n1 = 8
# n2 = 4

# temp = 6
# 2 -> 8 -> 4
# n1 = 4
# n2 = 6

# temp = 

        