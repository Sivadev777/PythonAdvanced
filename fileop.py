#write a program to find a word in a file
# w=input("enter the word to search")
# f=open("p.txt","r")
# s=f.read()
# if w in s:
#     print("word found")
# else:
#     print("word not found")

#wap to print the  last five lines from a file
# f=open("p.txt","r")
# s=f.readlines()
# # print(s[-5:])
# for i in range(-5,0,-1):
#     print(s[i])
#
#
#
# # wap to find the number of letters , digits and space inside the file
# f=open("p.txt","r")
# s=f.read()
# count_l=0
# count_d=0
# count_s=0
# for i in s:
#     if i.isalpha():
#         count_l+=1
#     elif(i.isdigit()):
#         count_d+=1
#     elif(i.isspace()):
#         count_s+=1
#     else:
#         pass
#
# print("count of letter",count_l)
# print("count of digit",count_d)
# print("count of spaces",count_s)


#wap to change the second line inside the file
f=open("p.txt","r")
s=f.readlines()
s[1]="line 2 changed\n"     #updating second line in list


f=open("p.txt","w")
f.writelines(s)           #write it into text file using writelines