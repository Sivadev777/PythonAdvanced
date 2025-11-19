# to read a file
# f=(open("k.txt","r"))
# s=f.read()
# print(s)
# s=f.read(5)
# print(s)
#
# s=f.read()
# print(type(s))
#
# s=f.readline()
# print(s)

#read()---reads complete file from beg to end
#read(size)--reads the specified number of characters from the file
#readlines()--reads the complete file from beg to end.but it returns list of lines
#readline()--reads a single line from a file

#write a program to find the number of lines in a file
f=open("k.txt","r")
s=f.readlines()
print(len(s))


#wap to find the number of words in a file
f=open("k.txt","r")
s=f.read()
l=s.split()
print(len(l))
