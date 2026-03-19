#A -> B
#!    !
#C -> D 
#if a method is inherited in Class D
#from which class will it get called. A? B? C?

class A:
    label = "A : Base Class"

class B(A):
    label = "B : Masala blend"

class C(A):
    label = "C : Herbal blend"

class D(B,C):
    #label = ""
    pass

cup = D()
print(cup.label)
print(D.__mro__)