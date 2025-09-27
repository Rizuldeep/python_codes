#operator overloading
class Dog :
    def ___init__(self,name,age):
        self.name = name
        self.age = age
    def __gt__(self,other):
        return Ture if self.age > other.age else false


roger=Dog('Roger',8)
syd=Dog('Syd',7)

print (roger > syd)