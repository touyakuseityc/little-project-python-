class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    def append(self,data):
        new_node=Node(data)

        if self.head is None:
            self.head=new_node
            return

        current=self.head

        while current.next is not None:
            current=current.next

        current.next=new_node

    def delete(self,target):
        current=self.head
        previous=None
        while current is not None:
            if current.data==target:
                if previous is None:
                    self.head=current.next
                else:
                    previous.next=current.next
                return True
            previous=current
            current=current.next
        return False
    
    def insert(self,data,target):
        new_node=Node(data)
        current=self.head
        while current is not None:
            if current.data==target:
                new_node.next=current.next
                current.next=new_node
                return True
            current=current.next
        return False

    def prepend(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node