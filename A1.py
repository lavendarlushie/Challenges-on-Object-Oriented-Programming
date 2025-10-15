class A:
    def __init__(self,a):
        self.a=a

    def __lt__(self,other):
        if(self.a<other.a):
            return "object 1 is less than object 2"
        else:
            return "object 2 is less than object 1"
        
    def __eq__(self,other):
        if (self.a==other.a):
            return "Both are equal"
        else:
            return "Not equal"
        
obj1=A(2)
obj2=A(3)
print("Passed Value :",obj1.a,",",obj2.a)
print(obj1<obj2 ,"\n\n")

obj3=A(7)
obj4=A(5)
print("Passed Value :",obj3.a,",",obj4.a)
print(obj3==obj4)