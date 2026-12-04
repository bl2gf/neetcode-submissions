# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        previousNode = None
        curNode = head
        while curNode != None:
            nextNode = curNode.next
            curNode.next = previousNode
            previousNode = curNode
            curNode = nextNode
        return previousNode