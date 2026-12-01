class Node:
    def __init__(self, data):
        self.data=data
        self.next=None

class SLL:
    def __init__(self):
        self.head=None

    def is_empty(self):
        return self.head is None
    
    def append(self, data):
        new_node=Node(data)
        if self.is_empty():
            self.head = new_node
            return
        else:
            curr = self.head
            while curr.next is not None:
                curr=curr.next
            curr.next=new_node
    
    def insert(self, data, pos):
        new_node=Node(data)
        if pos == 1:
            new_node.next=self.head
            self.head = new_node
            return
        else:
            curr=self.head
            for i in range(1, pos-1):
                curr = curr.next
            new_node.next = curr.next
            curr.next = new_node

    def delete(self, value):
        curr = self.head
        temp=curr.next

        if self.head.data==value:
            self.head=self.head.next
            return

        while curr.next != None:
            if curr.next.data==value:
                curr.next=curr.next.next
                temp.data=None
            curr=curr.next
            temp=temp.next

    
    def display(self):
        curr=self.head
        while curr is not None:
            print(curr.data, end=" ")
            curr=curr.next
        print()

    def search(self, value):
        curr=self.head
        isfound=False
        while curr != None:
            if curr.data==value:
                isfound=True
            curr=curr.next
        if isfound:
            print("Data Found")
        else:
            print("Data not Found")


list=SLL()
list.append(10)         
list.append(20)         
list.append(30)         
list.append(40)         
list.display()
list.insert(50, 3)
list.display()
list.delete(20)
list.display()
list.search(100)
