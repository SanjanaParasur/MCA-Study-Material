class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class queue:
    def __init__(self):
        self.front =self.rear = None

    def enqueue(self, data):
        new_node = Node(data)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node


    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return
        else:
            curr = self.front
            print("Dequeued element:", curr.data)
            self.front = curr.next

            

    def printqueue(self):
        if self.front is None:
            print("Queue is empty")
            return
        curr = self.front
        while curr != None:
            print(curr.data,end=" ")
            curr = curr.next
        print()

q = queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)

q.printqueue()
q.dequeue()
q.printqueue()