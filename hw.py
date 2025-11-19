# Write a Python program using class methods and a looping menu to manage student records.
#
# Menu:
#
# 1. Add student (roll no,name, marks)
# 2. Display all students
# 3. Delete a student
# 4. Update marks of a student
# 5. Search student by name
# 6. Exit



class Student:
    def __init__(self):
        self.name = input("Enter your name: ")
        self.rollno =int(input("Enter your roll no: "))
        self.marks = int(input("Enter your marks: "))
        print("student added successfully")
    def display_student(self):
            print("name",self.name)
            print("roll no",self.rollno)
            print("marks",self.marks)
            print("student details displayed successfully")


    def delete_student(self,student):
            student.remove(self)
            print("student deleted successfully")

    def update_mark(self):
        print("Marks updated successfully")

    def search_student(self):
        print("student name",self.name)


# Looping menu
student=[]

while True:
    print("\n--- Student Records Menu ---")
    print("1. Add student (roll no, name, marks)")
    print("2. Display all students")
    print("3. Update marks of a student")
    print("4. Delete a student")
    print("5. Search student by name")
    print("6. Exit")


    ch = int(input("Enter your choice: "))
    if ch == 1:
        s=Student()
        student.append(s)

    elif ch == 2:
        if student:
            for i in student:
                i.display_student()
                break
            else:
                print("No student added")

    elif ch == 3:
        rollno=int(input("Enter your roll no: "))
        for i in student:
            if i.rollno==rollno:
                new_marks=int(input("Enter new marks "))
                i.marks=new_marks
                print("Marks updated successfully")
                break

    elif ch == 4:
        if student:
            for i in student:
                i.delete_student(student)
                break
            else:
                print("student not found")

    elif ch == 5:
        name=input("Enter the name: ")
        for i in student:
            if i.name==name:
                i.display_student()
                break
            else:
                print("student not found")

    elif ch == 6:
        print("Exiting program")
        break

















