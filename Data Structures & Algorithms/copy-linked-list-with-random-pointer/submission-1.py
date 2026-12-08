"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        copyNodesMap = {}
        if head == None:
            return None
        headCopy = Node(head.val, head.next, None)
        copyNode = headCopy
        copyNodesMap[head] = headCopy
        node = head.next
        while node:
            copy = Node(node.val, node.next, None)
            copyNodesMap[node] = copy
            copyNode.next = copy

            copyNode = copy
            node = node.next

        node = head
        copy = headCopy
        while node:
            if node.random:
                randomCopy = copyNodesMap[node.random]
            else:
                randomCopy = None
            copy.random = randomCopy
            node = node.next
            copy = copy.next
        return headCopy
        
