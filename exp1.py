# try:
#     n1=int(input("enter first number"))
#     n2=int(input("enter second number"))
#     s=n1+n2
#     print(s)
# except:
#     print("invalid input")
# else:
#     pass


#write a program that take a number as input from user and finds the factorial of that number using
# math.factorial(). use a try except block to handle the value error if user inputs negative number or
#     a character input

# import math
# try:
#     n = int(input("Enter a number: "))
#     m = math.factorial(n)
# except:
#     print("Invalid input")
# else:
#     print(m)








#1)write a program to open a file(eg.text) in read mode . if the file doesn't exist
#catch the exception and print error message " File does not Exist "

# try:
#     f = open("d.txt", "r")
#     print(f.read())
#     f.close()
# except FileNotFoundError:
#     print("File doesnotexist")


#
import math
while True:
    try:
        n=int(input("Enter a number: "))
        m=math.factorial(n)


    except ValueError:
        print("Invalid input")

    else:
        print(m)
        break

# try:
#     n1=int(input("enter the number"))
#     n2=int(input("enter the number"))
#     r=n1/n2
#     print(r)
# except ZeroDivisionError:
#     print("zero division error")
# except ValueError as e:
#       print(type(e)) #type of exception
#     print(e) #description
#     # print("value error")
# except:
#     print("error")
# else:
#     pass

