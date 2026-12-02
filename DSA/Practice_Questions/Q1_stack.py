# Stack
# A railway reservation system maintains recently booked tickets using a stack. The latest booking is cancelled first.
# Requirements:
# 1.	Push a ticket ID whenever a ticket is booked.
# 2.	Display all booked ticket IDs.
# 3.	Cancel the most recently booked ticket.
# 4.	Display the cancelled ticket ID.
# 5.	Search for a particular ticket ID.
# 6.	Display the total number of booked tickets.

class Node:
    def __init__(self, data):
        self.data=data
        self.next=None

class Stack:
    def __init__(self):
        self.top=None
        self.count=0

    def push(self, data):
        new_node=Node(data)
        new_node.next=self.top
        self.top=new_node
        print("Ticket Booked ")

    def pop(self):
        if self.top is None:
            print("Stack is Empty")
            return
        print("Cancelled Ticket :")
        self.top=self.top.next

    def display(self):
        if self.top is None:
            print("Stack is Empty")
            return
        curr=self.top
        print("Booked Tickets :")
        while curr:
            print(curr.data,end=" ")
            curr=curr.next

    def peek(self):
        if self.top is None:
            print("Stack is Empty:")
            return
        print("Top Ticket :",self.top.data)

    def search(self, ticket):
        curr=self.top
        while curr:
            if curr.data == ticket:
                print("Ticket Found")
                return
            curr=curr.next
        print("Ticket Not Found")

    def count_node(self):
        curr=self.top
        self.count=0
        while curr:
            self.count+=1
            curr=curr.next
        print("Total Booked Tickets :",self.count)

s1=Stack()

while True:

    print("\n 1.Book ticket :")
    print("2. Cancel Ticket :")
    print("3. Display Ticket :")
    print("4. Display Top ticket :")
    print("5. Search Ticket :")
    print("6. Count Ticket :")
    print("7. Exit")

    choice=int(input("Enter Your Choice :"))

    if choice==1:
        ticket=int(input("Enter Ticket Id :"))
        s1.push(ticket)

    elif choice==2:
        s1.pop()

    elif choice==3:
        s1.display()

    elif choice==4:
        s1.peek()

    elif choice==5:
        ticket=int(input("Enter Ticket ID to search :"))
        s1.search(ticket)

    elif choice==6:
        s1.count_node()

    elif choice==7:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
    