class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None

class Solution:
    def reverse(self, head):
        # code here
        if head is None:
            return 
        
        prev =None
        current = head
        
        while current:
            current.next,current.prev = current.prev, current.next
            
            prev = current
            current = current.prev
        
        return prev
    
