class ListNode():
    #creating an empty node
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        self.prev = None

class MyLinkedList:

    #create dummy linkedlist
    def __init__(self):
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        curr = self.head.next
        while curr!=self.tail and index>0:
            curr = curr.next
            index-=1

        if curr and curr!= self.tail and index == 0:
            return curr.val
        return -1
        

    def addAtHead(self, val: int) -> None:
        #add after head
        node = ListNode(val)
        curr = self.head.next
        node.prev = self.head
        node.next = curr
        self.head.next = node
        curr.prev = node
        self.size += 1

    def addAtTail(self, val: int) -> None:
        node = ListNode(val)

        curr = self.head
        temp = curr
        while curr != self.tail:
            temp = curr
            curr = curr.next

        temp.next = node
        node.prev = temp
        node.next = self.tail
        self.tail.prev = node
        self.size+=1
        return -1

    def addAtIndex(self, index: int, val: int) -> None:

        if index < 0 or index > self.size:
            return -1

        node = ListNode(val)
        curr = self.head.next
        while curr != self.tail and index > 0:
            curr = curr.next
            index -= 1

        if curr:
            node.prev = curr.prev
            node.next = curr
            curr.prev.next = node
            curr.prev = node
            self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
    
        curr = self.head
        temp = curr

        while curr and index:
            temp = curr
            curr = curr.next
            index-=1
            
        if curr.next != self.tail:
            deleted = curr.next
            after = deleted.next

            curr.next = after
            after.prev = curr

            deleted.next = None
            deleted.prev = None
            self.size -= 1


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)