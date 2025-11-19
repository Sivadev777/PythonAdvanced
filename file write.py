#to write contents into a text file
# f=open("p.txt","w")   #if file already exist,it will erase the content inside the file
#                      #else it create a new empty txt file
# f.write("python\n")
# f.write("java")
# f=open('k.txt','w')
# f.write("python\n")
# f.write("java")

f=open("p.txt","w")
content="""python is a programming language"""
f.write(content)


