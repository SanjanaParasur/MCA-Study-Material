class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.count=0

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            print("Stack is empty")
            return
        print("Popped Element :",self.top.data)
        self.top = self.top.next

    def display(self):
        curr=self.top
        while curr:
            print(curr.data,end=" ")
            curr=curr.next

    def peek(self):
        if self.top is None:
            return None
        print("Top Element :",self.top.data)

    def count_node(self):
        curr=self.top
        while curr:
            self.count+=1
            curr=curr.next
        print("Total Nodes",self.count)



s1=Stack()
s1.push(10)
s1.push(20)
s1.push(30)
s1.push(40)
s1.display()
print()
s1.pop()
s1.display()
print()
s1.peek()
s1.count_node()