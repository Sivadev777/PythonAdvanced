# # Class Definition
# class Book:
#     def __init__(self):
#         print("\nEnter Book Details:")
#         self.bookid = input("Enter Book ID: ")
#         self.title = input("Enter Title: ")
#         self.author = input("Enter Author: ")
#         self.page = int(input("Enter Number of Pages: "))
#         self.price = int(input("Enter Price: "))
#         self.language = input("Enter Language: ")
#
#     # Getter methods
#     def getauthor(self):
#         print("Author:", self.author)
#
#     def getprice(self):
#         print("Price:", self.price)
#
#     def gettitle(self):
#         print("Title:", self.title)
#
#     # Setter methods
#     def setauthor(self):
#         self.author = input("Enter new Author: ")
#
#     def setprice(self):
#         self.price = float(input("Enter new Price: "))
#
#     def settitle(self):
#         self.title = input("Enter new Title: ")
#
#
# # Create two objects dynamically
# b1 = Book()
# b2 = Book()
#
# # Call getter methods
# print("\n--- Book 1 Details ---")
# b1.gettitle()
# b1.getauthor()
# b1.getprice()
#
# print("\n--- Book 2 Details ---")
# b2.gettitle()
# b2.getauthor()
# b2.getprice()
#
# # Update Book 1 details using setters
# print("\nUpdate Book 1 Details:")
# b1.settitle()
# b1.setauthor()
# b1.setprice()
#
# # Show updated details
# print("\n--- Updated Book 1 Details ---")
# b1.gettitle()
# b1.getauthor()
# b1.getprice()







# import math
#
# class Circle:
#     def __init__(self):
#         self.radius = int(input("Enter the radius: "))
#
#     def getarea(self):
#         area = math.pi * self.radius ** 2
#         print("Area:", area)
#
#     def getperimeter(self):
#         perimeter = 2 * math.pi * self.radius
#         print("Perimeter:", perimeter)
#
#
# # Create 2 circle objects
# c1 = Circle()
# c2 = Circle()
#
# # Call methods
# # print("\nCircle 1:")
# c1.getarea()
# c1.getperimeter()
#
# # print("\nCircle 2:")
# c2.getarea()
# c2.getperimeter()






class Account:
    def __init__(self):
        self.acctnumber = int(input("Enter Account Number: "))
        self.acctname = input("Enter Account Name: ")
        self.balance = int(input("Enter Initial Balance: "))

    def deposit(self):
        amount = int(input("Enter amount to deposit: "))
        self.balance=self.balance+amount
        self.showbalance()

    def withdraw(self):
        amount =int(input("Enter amount to withdraw: "))
        self.balance=self.balance-amount
        self.showbalance()





    def showbalance(self):
        print("Account Balance:", self.balance)

x=Account()
x.deposit()
x.withdraw()
x.showbalance()
y=Account()
y.deposit()
l=[x,y]
for i in l:
    print(i.acctnumber,i.acctname,i.balance)



# Create Account object
acc1 = Account()

# Perform operations
print("\n--- Account Operations ---")
acc1.showbalance()
acc1.deposit()
acc1.withdraw()
acc1.showbalance()
#
#
