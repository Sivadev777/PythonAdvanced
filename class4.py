# class Person:
#     def __init__(self):
#         self.name =input("Enter your name: ")
#         self.age = input("Enter your age: ")
#     def show(self):
#         print(self.name, self.age)
#
# class Student(Person):
#     def __init__(self):
#         super().__init__()             #calls init defined in parent
#         self.rollno=int(input("Enter your roll no: "))
#         self.course=input("Enter your course: ")
#     def show(self):
#         super().show()                   #calls show() defined in parent
#         print(self.rollno,self.course)
#
# s=Student()
# s.show()                   #calls show() function defined in child class


# class Company():
#     def __init__(self):
#         self.company_name=input("Enter your company name: ")
#     def show_company(self):
#         print(self.company_name)
# class Employee(Company):
#     def __init__(self):
#         super().__init__()
#
#         self.name=input("Enter your name: ")
#         self.age=input("Enter your age: ")
#         self.empid=int(input("Enter your employee id: "))
#
#         self.salary=int(input("Enter your salary: "))
#     def get_salary(self):
#
#         print(self.empid)
#         print(self.salary)
#
# e=Employee()
# e.show_company()
# e.get_salary





#
# class Hospital:
#     def __init__(self):
#         self.hos_name=input("Enter Hospital name")
#     def show_hospital(self):
#         print("Hospital Name",self.hos_name)
# class Department:
#     def __init__(self):
#         self.dept_name = input("Enter Department name")
#
#     def show_department(self):
#         print("Department Name", self.dept_name)
#
# class Patient(Hospital,Department):
#     def __init__(self):
#         Hospital.__init__(self)
#         Department.__init__(self)
#         self.name=input("Enter name")
#         self.age=int(input("Enter age"))
#         self.gender=input("Enter gender")
#         self.admission_date=input("Enter Admission Date")
#         self.bedno=input("Enter Bed Number")
#         self.discharge_date=""
#
#     def set_discharge(self):
#         self.discharge_date=input("Enter Discharge Date")
#     def full_summary(self):
#         Hospital.show_hospital(self)
#         Department.show_department(self)
#         print("Patient Details")
#         print(self.name,self.age,self.gender,self.admission_date,self.bedno)
#         if(self.discharge_date!=""):
#             print(self.discharge_date)
#         else:
#             print("not yet discharged ")
#
# p=Patient()
# p.full_summary()
# p.set_discharge()

class Category:
    def __init__(self):
        self.cat_name = input("Enter category name: ")

    def show_category(self):
        print("Category Name:", self.cat_name)

class Product(Category):
    def __init__(self):
        super().__init__()
        self.prod_name = input("Enter product name: ")
        self.price = int(input("Enter price: "))
        self.quantity = int(input("Enter quantity: "))

    def total_price(self):
        self.total_price = self.price * self.quantity
        print("Total Price:", self.total_price)

p = Product()
p.show_category()
p.total_price()

 


