class Node:
    def __init__(self, val, next):
        self.val = val
        self.next = next 
class MyLinkedList:

    def __init__(self):
        self.tail = Node(None, None)
        self.head = Node(None, self.tail)
        self.last = self.head
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        self.cur = self.head
        for i in range(index + 1):
            self.cur = self.cur.next
        return self.cur.val
        

    def addAtHead(self, val: int) -> None:
        newnode = Node(val, None)
        newnode.next = self.head.next
        self.head.next = newnode
        if newnode.next == self.tail:
            self.last = newnode
        self.size += 1
        

    def addAtTail(self, val: int) -> None:
        newnode = Node(val, None)
        newnode.next = self.tail
        self.last.next = newnode
        self.last = newnode
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return 
        self.cur = self.head
        for i in range(index):
            self.cur = self.cur.next
        newnode = Node(val, None)
        newnode.next = self.cur.next
        self.cur.next = newnode 
        if newnode.next == self.tail:
            self.last = newnode
        self.size += 1
        
        

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return 
        self.cur = self.head
        for i in range(index):
            self.cur = self.cur.next
        self.cur.next = self.cur.next.next
        if self.cur.next == self.tail:
            self.last = self.cur
        self.size -= 1


        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)