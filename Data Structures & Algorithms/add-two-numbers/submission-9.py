# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = previous = ListNode(0)
        carry = 0
        while l1 or l2 or carry > 0:
            if not l1:
                l1 = ListNode(0)
            if not l2:
                l2 = ListNode(0)
            val = l1.val + l2.val + carry
            carry = 0
            if val > 9:
                carry = 1
                val -= 10

            # carry = val // 10
            # val = val % 10
            newNode = ListNode(val)
            previous.next = newNode
            l1 = l1.next
            l2 = l2.next
            previous = previous.next
        return dummy.next