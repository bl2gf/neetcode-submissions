class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = doubleListNode([None, None])
        self.tail = doubleListNode([None, None])
        self.head.next = self.tail
        self.tail.previous = self.head
        self.lookup = {}
        

    def get(self, key: int) -> int:

        n = self.lookup.get(key, None)
        if n == None:
            # print("looked for ", key)
            return -1
        newN = doubleListNode([key, n.val[1]], None, None)
        moveToFront(self.head, newN)
        self.lookup[key] = newN
        removeN(n)
        # print("get ", key)
        # printList(self.head)
        return newN.val[1]

    def put(self, key: int, value: int) -> None:
        # print("put ", key, value)
        n = self.lookup.get(key, None)
        if n:
            newN = doubleListNode([key, value], None, None)
            moveToFront(self.head, newN)
            self.lookup[key] = newN
            removeN(n)
            # print("updating ", key, value)
            # printList(self.head)
        else:
            n = doubleListNode([key, value], None, None)
            self.lookup[key] = n
            moveToFront(self.head, n)
            # print("putting ", key, value)
            # printList(self.head)            
            if(len(self.lookup) > self.capacity):
                # print("before removing after put", key, value)
                # printList(self.head)
                removeFromBack(self.tail, self.lookup)
                # print("after removing after put", key, value)
                # printList(self.head)
                
def printList(head):
    text = "start print: "
    node = head.next
    while node:
        text = text + str(node.val) + " -> "
        node = node.next
    print(text)
        
#iniaitize linked list with nodes of -1 val (actually don't if we just check length of hasmap, only initizlize head and tail)
#keep a head and tail dummy node (doesn't count towards capacity)

#hasmap of key is the key from get(int key) val is the node

# on get or put that exists, move node to front of the linked list and update the left and right nodes to connect to each other

# on put that doesn't exist, add node at front and add to hasmap, check length of hashmap. if over capacity, remove last node (tail) and remove from hasmap

def moveToFront(head, n) -> None:
    if head.next == n:
        return
    newSecond = head.next
    head.next = n
    n.next = newSecond
    n.previous = head
    newSecond.previous = n

def removeN(n) -> None:
    tempBack = n.previous
    tempFront = n.next
    # print("removing ", tempBack.val, n.val, tempFront.val)
    tempBack.next = tempFront
    tempFront.previous = tempBack
    del n

def removeFromBack(tail, lookup) -> None:
    toRemove = tail.previous
    # printList(tail)
    toRemoveKey = toRemove.val[0]
    del lookup[toRemoveKey]
    removeN(toRemove)
    # printList(tail)

class doubleListNode:
    def __init__(self, val, next = None, previous = None):
        self.val = val
        self.next = next
        self.previous = previous

    def val(self):
        return self.val

    def next(self):
        return self.next
    
    def previous(self):
        return self.previous