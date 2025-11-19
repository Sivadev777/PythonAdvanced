import sys


def file_write():
    file_name=input("Enter file name: ")
    f=open(file_name,"w")
    content=input("Enter content: ")
    f.write(content)
    f.close()
def file_read():
    file_name=input("Enter file name: ")
    f=open(file_name,"r")
    content=f.read()
    print(content)
    f.close()
def file_append():
    file_name=input("Enter file name: ")
    f=open(file_name,"a")
    content=input("Enter content: ")
    f.write(content)
    f.close()

def file_search():
    file_name=input("Enter file name: ")
    words=input("Enter words to search: ")
    f=open(file_name,"r")
    content=f.read()
    if words in content:
        print(words)


def file_delete():
    file_name=input("Enter file name: ")
    import os
    os.remove(file_name)
    print(file_name,"File Deleted")

def exit():
    exit


while(True):
        print("Menu driven -File")
        print("1.write a file")
        print("2.read a file")
        print("3.append a file")
        print("4.search a file")
        print("5.delete a file")
        print("6.exit")

        choice = int(input("Enter the choice: "))
        if choice == 1:
            file_write()

        elif choice == 2:
             file_read()
        elif choice == 3:
             file_append()
        elif choice == 4:
             file_search()

        elif choice == 5:
             file_delete()
        else:
              exit()