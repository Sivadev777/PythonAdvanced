#Method Overloading


class A:
    def show(self):
        print("hi")
    def show(self,a):
        print(a)
    def show(self,a,b):
        print(a,b)
a=A()
# a.show()
# a.show(10)
a.show(10,20)



