#Inheritance and overiding
class Animal:
    def __init__(self,name):
        self.name=name
    def sound(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name) #calling the properties of dog from animal,if we didnt mention animal in dog,name cant be inherited
        self.breed=breed
    def sound(self):
        return f"{self.name} barks" #it is used for avoiding reptition of codes and properties

name=input("Enter the name of the dog: ")
breed=input("Enter the breed of the dog: ")
d=Dog(name,breed)
a=Animal(name)
print(d.sound())
print(a.sound())

#overloading with default arguments 
class Test:
    def show(self, a=None, b=None):
        print(a, b)

t = Test()
t.show(10)
#bt.show(10, 20,30) #throws an error

#overloading with variable length arguments
class Math:
    def add(self,*numbers):
        results=0
        for i in numbers:
            results+=i
        return results
a=Math()
print(a.add(1,2,2,3,4,5))