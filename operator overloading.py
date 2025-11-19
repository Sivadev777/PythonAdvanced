

class A:
    def __init__(self):
        self.x=int(input("enter a number"))
    def __add__(self,other):
        return self.x+other.x
    def __sub__(self,other):
        return self.x-other.x
# print(10+20)
a=A()
b=A()
print(a+b)
print(a-b)
# print("12"+"34") #str +str --built in function

#Dunder method-Magic method
#it is applicable in list,string and not applicable in dictionary