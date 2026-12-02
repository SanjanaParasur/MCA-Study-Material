
class Node:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    def enqueue(self, pid, name, priority):
        new_node = Node(pid, name, priority)

        if self.front is None or priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
        else:
            curr = self.front

            while curr.next and curr.next.priority <= priority:
                curr = curr.next

            new_node.next = curr.next
            curr.next = new_node

        print("Patient Added Successfully")

    def display_next(self):
        if self.front is None:
            print("Queue is Empty")
            return

        print("Next Patient:", self.front.name)
        print("Patient ID:", self.front.pid)
        print("Priority:", self.front.priority)

    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")
            return

        print("Treated Patient:", self.front.name)
        self.front = self.front.next

    def display_all(self):
        if self.front is None:
            print("Queue is Empty")
            return

        curr = self.front

        while curr:
            print("ID:", curr.pid,
                  "Name:", curr.name,
                  "Priority:", curr.priority)
            curr = curr.next


q = PriorityQueue()

q.enqueue(101, "Rahul", 3)
q.enqueue(102, "Amit", 1)
q.enqueue(103, "Priya", 2)
q.enqueue(104, "Sneha", 1)

print("\nAll Waiting Patients:")
q.display_all()

print()
q.display_next()

print()
q.dequeue()

print("\nAfter Treatment:")
q.display_all()
