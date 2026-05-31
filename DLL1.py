class Node:
    def __init__(self,val):
        self.val = val
        self.next = next
class DLL:
    def __init__(self):
        self.head = None
    
    def insertAtHead(self,val):
        newNode = Node(val)
        if self.head is None:
            self.head = newNode
        else:
            newNode.next = self.head
            self.head.prev = newNode
            self.head = newNode 
    def append(self,val):
        newNode = Node(val)
        if not self.head:
            self.head = newNode
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = newNode
        newNode.prev = current
    def insertAt(self,pos,val):
        newNode = Node(val)
        if pos == 0:
            newNode.next = self.head
            if self.head:
                self.head.prev = newNode
            self.head = newNode
            return
        index = 0
        temp = self.head

        while index and temp < pos-1:
            temp = temp.next
            index += 1
        
        if temp is None:
            print("pos index out of bounds")

        newNode.next = temp.next
        newNode.prev = temp
        if temp.next:
            temp.next.prev = newNode

        temp.next = newNode

    def traverse(self):
        temp = self.head
        if self.head is None:
            print("list is empty")
            return
        while temp is not None:
            print(temp.val, end = " ")
            temp = temp.next
        print("None")
        return

    def deleteHead(self):
        if self.head is None:
            print("deletion is not possible")
            return
        if self.head.next is None:
            self.head = None
            return
        
        newHead = self.head.next
        newHead.prev = None
        self.head = newHead

    def deleteEnd(self):
        if self.head is None:
            print("deletion is not possible")
            return
        if self.head.next is None:
            self.head = None
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.prev.next = None

    def deleteAt(self,pos,val):
        if pos == 0:
            
        
        
        
        

    
        

        