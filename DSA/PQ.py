class Node:
    def __init__(self, data, pr):
        self.data = data
        self.pr = pr
        self.next = None

class pq:
    def __init__(self):
        self.front = self.rear = None

    def isempty(self):
        return self.front is None
    
    def enqueue(self, data, pr):
        new_node = Node(data, pr)
        if self.isempty():
            self.front = self.rear = new_node
            return
        
        elif self.front.pr > new_node.pr:
            new_node.next = self.front

            self.front = new_node
            return 
        
        else:
            curr = self.front
            while curr.next != None and curr.next.pr <= new_node.pr:
                curr = curr.next
            new_node.next = curr.next
            curr.next = new_node
            if new_node.next is None:
                self.rear = new_node
                return
                
    def dequeue(self):
        if self.isempty():
            print("Queue is Empty")
            return
        else:
            print("Dequeued",self.front.data)
            self.front = self.front.next
            
                    
    def display(self):
        if self.isempty():
            print("Queue is Empty")
            return
        curr = self.front
        while curr !=  None:
            print(curr.data, "Priority: ",curr.pr)
            curr = curr.next
        print()

q = pq()
q.enqueue(1,4)


q.enqueue(15,3)
q.enqueue(75,2)
q.enqueue(55,6)

q.display()
# q.dequeue()
# q.display()