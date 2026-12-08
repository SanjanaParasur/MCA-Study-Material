# Scenario 1: College Library Management System
# Practice Question 1
#  MCA Python Practical


# A college wants to develop a simple Library Management System using Python.

# Create a program with the following requirements:

# 1. Classes and Objects
# - Create a Book class.
# - Accept book ID, title, author and price.
# - Use a constructor to initialize the values.
# 2. Encapsulation
# - Store the book price as a private variable.
# - Create getter and setter methods.
# - Price cannot be negative.
# - If an invalid price is entered, print an appropriate message.
# 3. Class and Instance Variables
# - Create a class variable total_books.
# - Increase it whenever a new book object is created.
# - Display the total number of books.
# 4. Inheritance
# - Create a ReferenceBook class inheriting from Book.
# - Add an additional attribute called department.
# - Override a method to display book details.
# 5. Exception Handling
# - Handle invalid numeric input using ValueError.
# - Use finally to print "Library operation completed".
# 6. Modules
# - Create a separate module called book_utils.py.
# - Write a function to calculate a discount on the book price.
# - Import and use that function in your main program.
# 7. Date and Time

# - Display the current date and time when a book is added.

# 8. Multithreading
# - Create two functions:
#   - issue_report() – waits 2 seconds and prints the issue report.
#   - return_report() – waits 3 seconds and prints the return report.
# - Execute both functions using two separate threads.
# Expected output (example)

# ```
# Book ID: 101
# Title: Python Programming
# Author: ABC
# Price: 500
# Book added successfully!

# Discounted Price: 450
# Date Added: 30-11-2026

# Total Books: 1

# Generating reports...
# Issue Report Generated
# Return Report Generated

# Library operation completed
# ```

# Output order may vary because of multithreading.



#from book_utils import calculate_discount
from datetime import datetime
import time
import threading

class book:
    totalbooks = 0
    def __init__(self, bookid, title, author):
        self.bookid = bookid
        self.title = title
        self.author = author
        self.__price =0
        book.totalbooks += 1
        self.date = datetime.now()
        print("Book added successfully")


    def getprice(self):
        return self.__price
    
    def setprice(self, price):
        try:
            if type(price) != int:
                raise TypeError("Price should be a number")
            elif price < 0:
                raise ValueError("Invalid price")
            self.__price = price
        except (ValueError, TypeError) as e:
            print(e)
            
    def display(self):
        print("Title: ", self.title)
        print("Book Id: : ", self.bookid)
        print("Author: ", self.author)
        print("Issuing date:", self.date.strftime("%d-%m-%Y %H:%M:%S"))
        print("Price: ", self.getprice())
        #calculate_discount(self.getprice())
        
    def issue_book():
        time.sleep(2)
        print("Issue report Generated")
    def return_book():
        time.sleep(3)
        print("Return report Generated")
        
        
class ReferenceBook(book):
    def __init__(self, bookid, title, author, department):
        super().__init__(bookid, title, author)
        self.department = department
        
    def display(self):
        super().display()
        print("Department: ", self.department) 
        
    
    
b1 = book(101, "Python Programming", "ABC")
b2 = book(102, "Java Programming", "XYZ")
r1 = ReferenceBook(1001, "HTML", "ABC", "MCA")
b1.setprice("A")
b2.setprice(500)
r1.setprice(6969)

b1.display()
print()
b2.display()
print()
r1.display()
print("Total books: ", book.totalbooks)
print("Generating reports...")
re1 = threading.Thread(target=book.issue_book)
re2 = threading.Thread(target=book.return_book)
re1.start()
re2.start()
re1.join()
re2.join()
print("Library operation completed")




# ``book_utils.py``:
# def calculate_discount(price):
#     discount = price * 0.10
#     discounted_price = price - discount
#     print("Discounted Price: ", discounted_price)