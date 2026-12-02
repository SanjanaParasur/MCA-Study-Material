
class Node:
    def __init__(self, pid, name, qty, price):
        self.pid = pid
        self.name = name
        self.qty = qty
        self.price = price
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Add product
    def add_product(self, pid, name, qty, price):
        new_node = Node(pid, name, qty, price)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new_node

        print("Product Added Successfully")

    # Search product by ID
    def search(self, pid):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                print("Product Found:", temp.name)
                return
            temp = temp.next

        print("Product Not Found")

    # Update product quantity
    def update(self, pid, qty):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                temp.qty = qty
                print("Quantity Updated Successfully")
                return
            temp = temp.next

        print("Product Not Found")

    # Delete product
    def delete(self, pid):
        if self.head is None:
            print("List is Empty")
            return

        if self.head.pid == pid:
            self.head = self.head.next
            print("Product Deleted Successfully")
            return

        temp = self.head

        while temp.next is not None:
            if temp.next.pid == pid:
                temp.next = temp.next.next
                print("Product Deleted Successfully")
                return
            temp = temp.next

        print("Product Not Found")

    # Display all products
    def display(self):
        if self.head is None:
            print("List is Empty")
            return

        temp = self.head

        while temp is not None:
            print("ID:", temp.pid, "Name:", temp.name,
                  "Quantity:", temp.qty, "Price:", temp.price)
            temp = temp.next

    # Find highest price product
    def highest_price(self):
        if self.head is None:
            print("List is Empty")
            return

        temp = self.head
        high = temp

        while temp is not None:
            if temp.price > high.price:
                high = temp
            temp = temp.next

        print("Highest Price Product:", high.name)
        print("Price:", high.price)

    # Display products below specified quantity
    def low_quantity(self, limit):
        temp = self.head

        while temp is not None:
            if temp.qty < limit:
                print("ID:", temp.pid, "Name:", temp.name,
                      "Quantity:", temp.qty)
            temp = temp.next


# Main program
l = LinkedList()

l.add_product(101, "Rice", 10, 60)
l.add_product(102, "Sugar", 5, 45)
l.add_product(103, "Oil", 8, 150)
l.add_product(104, "Wheat", 20, 40)

print("\nAll Products:")
l.display()

print("\nSearching Product:")
l.search(102)

print("\nUpdating Quantity:")
l.update(102, 15)

print("\nDeleting Product:")
l.delete(104)

print("\nProducts After Update and Delete:")
l.display()

print("\nHighest Price Product:")
l.highest_price()

print("\nProducts With Quantity Below 10:")
l.low_quantity(10)
