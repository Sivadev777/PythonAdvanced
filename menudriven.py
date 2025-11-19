
# class Account:
#     def __init__(self):
#         print("\nEnter Account Details:")
#         self.acctnumber = input("Enter Account Number: ")
#         self.acctname = input("Enter Account Name: ")
#         self.balance = float(input("Enter Initial Balance: "))
#
#     def deposit(self):
#         amount = int(input("Enter amount to deposit: "))
#         self.balance = self.balance + amount
#         print("Deposited:", amount)
#
#     def withdraw(self):
#         amount = float(input("Enter amount to withdraw: "))
#         self.balance = self.balance - amount
#         print("Withdrew:", amount)
#
#     def showbalance(self):
#         print("Account Balance:", self.balance)
#
#
# # List to store accounts
# l = []
#
# # Menu-driven program
# while True:
#     print("\n--- BANK MENU ---")
#     print("1. Create Account")
#     print("2. Deposit")
#     print("3. Withdraw")
#     print("4. Show Balance")
#     print("5. Exit")
#
#
#     ch = int(input("Enter your choice: "))
#
#     if ch == 1:
#         a = Account()
#         l.append(a)
#         print("Account created successfully!")
#
#     elif ch == 2:
#         number = input("Enter account number: ")
#         for i in l:
#             if i.acctnumber == number:
#                 i.deposit()
#                 break
#         else:
#             print("Account not found!")
#
#     elif ch == 3:
#         number = input("Enter account number: ")
#         for i in  l:
#             if i.acctnumber == number:
#                 i.withdraw()
#                 break
#         else:
#             print("Account not found!")
#
#     elif ch == 4:
#         number= input("Enter account number: ")
#         for i in l:
#             if i.acctnumber == number:
#                 i.showbalance()
#                 break
#         else:
#             print("Account not found!")
#
#
#     elif ch == 5:
#         print("Exiting...!")


class Book:
    def _init_(self):
        print("\nEnter Book Details:")
        self.bookno = input("Enter Book Number: ")
        self.title = input("Enter Title: ")
        self.author = input("Enter Author: ")
        self.price = float(input("Enter Price: "))
        self.pages = int(input("Enter Number of Pages: "))
        self.language = input("Enter Language: ")

    def show(self):
        print("\nBook Number:", self.bookno)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)
        print("Pages:", self.pages)
        print("Language:", self.language)

    def updatebook(self):
        print("\nEnter new details (leave blank to keep old value):")
        title = input("Enter new Title: ")
        author = input("Enter new Author: ")
        price = input("Enter new Price: ")
        pages = input("Enter new Pages: ")
        language = input("Enter new Language: ")


    def deletebook(self, l):
        l.remove(self)
        print("Book deleted successfully!")


# List to store books
l = []

# Menu-driven program
while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Add Book")
    print("2. Show All Books")
    print("3. Show Details of a Particular Book")
    print("4. Update a Book")
    print("5. Delete a Book")
    print("6. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        b = Book()
        l.append(b)

    elif ch == 2:
        if l:
            for i in l:
                i.show()

    elif ch == 3:
        number = input("Enter book number: ")
        for i in l:
            if i.bookno == number:
                i.show()
                break


    elif ch == 4:
        number = input("Enter book number to update: ")
        for i in l:
            if i.bookno == number:
                i.updatebook()
                break


    elif ch == 5:
        number = input("Enter book number to delete: ")
        for i in l:
            if i.bookno == number:
                i.deletebook(l)
                break
        else:
            print("Book does not exist")

    elif ch == 6:
        print("Exiting Library System... Goodbye!")
        break















