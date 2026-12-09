# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = previous = ListNode(0)
        while l1 and l2:
            newNodeVal = l1.val + l2.val
            overflow = False
            if newNodeVal > 9:
                newNodeVal -= 10
                overflow = True
            newNode = ListNode(newNodeVal)
            previous.next = newNode
            l1 = l1.next
            l2 = l2.next
            previous = previous.next
            if overflow:
                if l1:
                    l1.val +=1
                elif l2:
                    l2.val +=1
                else:
                    previous.next = ListNode(1)
                    previous = previous.next
        if l1:
            placeholder = l1    
            while l1:
                print(l1.val)
                overflow = False
                if l1.val > 9:
                    l1.val -= 10
                    overflow = True
                
                if overflow:
                    if l1.next:
                        l1.next.val +=1
                    else:
                        overflowNode = ListNode(1)
                        l1.next = overflowNode
                l1 = l1.next
            previous.next = placeholder
        
        elif l2:
            placeholder = l2    
            while l2:
                print(l2.val)
                overflow = False
                if l2.val > 9:
                    l2.val -= 10
                    overflow = True
                
                if overflow:
                    if l2.next:
                        l2.next.val +=1
                    else:
                        overflowNode = ListNode(1)
                        l2.next = overflowNode
                l2 = l2.next
            previous.next = placeholder
        return dummy.next