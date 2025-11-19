#Abstract class
import math
from abc import ABC, abstractmethod
# from collections.abc import async_generator
from tkinter.font import names


# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
#     @abstractmethod
#     def perimeter(self):
#         pass
# class Circle(Shape):
#     def __init__(self):
#         self.radius =int(input("Enter radius: "))
#     def area(self):
#         area =3.14* self.radius**2
#         print(area)
#
#     def perimeter(self):
#         perimeter=2*3.14 * self.radius
#         print(perimeter)
#
# c = Circle()
# c.area()
# c.perimeter()
# class Rectangle(Shape):
#     def __init__(self):
#         self.length =int(input("Enter length: "))
#         self.breadth = int(input("Enter breadth: "))
#     def area(self):
#         area=self.length*self.breadth
#         print(area)
#     def perimeter(self):
#         perimeter=2*(self.length+self.breadth)
#         print(perimeter)
#
# r = Rectangle()
# r.area()
# r.perimeter()

#create a payroll application using abstract class
#menu driven
#1 add employee
# empid
# names
# age

#2 salary details of a particular employee
#get salary ---monthly salary,hourly salary

class Employee(ABC):
    def __init__(self):
      self.name = input("Enter employee name: ")
      self.emp_id = int(input("Enter employee id: "))
      self.age = int(input("Enter employee age: "))
    @abstractmethod
    def get_salary(self):
        pass
class Fixed_salary(Employee):
    def __init__(self):
        super().__init__()

        self.monthly_salary = int(input("Enter monthly salary: "))
    def get_salary(self):
        print("monthly salary",self.monthly_salary)

class Hourly_salary(Employee):
    def __init__(self):
        super().__init__()
        self.hours = int(input("Enter hours: "))
        self.rate = int(input("Enter rate: "))
    def get_salary(self):
        print("hours",self.hours*self.rate)
l=[]
while True:
    print("payroll menu")
    print("1. add a employee")
    print("2. salary details")
    print("3.exit")
    ch=int(input("Enter choice: "))
    if ch == 1:
        type=input("Enter employee type: ")
        if type=="hourly":
            e=Hourly_salary()
            l.append(e)
        else:
            e=Fixed_salary()
            l.append(e)
    elif ch==2:
        id=int(input("Enter employee id: "))
        for i in l:
            if i.emp_id == id:
                i.get_salary()
                break
            else:
                print("Employee not found")
    else:
        exit()





