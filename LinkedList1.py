class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    
    def append(self,data):
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next
            curr.next = newNode
    def Traversal(self):
        if self.head == None:
            print("SLL is empty")
        else:
            curr = self.head
            while curr != None:
                print(curr.data, end=" ")
                curr = curr.next
            print(None)
    def insertAt(self,val,position):
        newNode = Node(val)
        if position == 0:
            newNode.next = self.head
            self.head = newNode
        else:
            count = 1
            current = self.head
            prev = None
            while count != position:
                prev = current
                current = current.next
                count+=1
            prev.next = newNode
            newNode.next = current
    
    def DeleteNode(self,value):
        temp = self.head
        if temp.next is not None:
            if temp.data == value:
                self.head = temp.next
            else:
                found = False
                prev = None
                while temp is not None:
                    if temp.data == value:
                        found = True
                        break
                    prev = temp
                    temp = temp.next
                if found:
                    prev.next = temp.next
                else:
                    print("Node Not found")

s11 = SinglyLinkedList()
s11.Traversal()
s11.append(10)
s11.append(20)
s11.append(30)
s11.append(40)
s11.insertAt(100,3)
s11.Traversal()
s11.DeleteNode(30)
s11.Traversal()

