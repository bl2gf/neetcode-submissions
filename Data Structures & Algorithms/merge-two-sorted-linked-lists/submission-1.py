# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        list1Node = list1
        list2Node = list2
        if list1Node is None:
            return list2
        if list2Node is None:
            return list1
        if list1Node.val < list2Node.val:
            head = list1Node
            list1Node = list1Node.next
        else:
            head = list2Node
            list2Node = list2Node.next
        previousNode = head
        while list1Node and list2Node:
            if list1Node.val < list2Node.val:
                previousNode.next = list1Node
                previousNode = list1Node
                list1Node = list1Node.next
            else:
                previousNode.next = list2Node
                previousNode = list2Node
                list2Node = list2Node.next

        if list1Node is None:
            previousNode.next = list2Node
        elif list2Node is None:
            previousNode.next = list1Node
        return head