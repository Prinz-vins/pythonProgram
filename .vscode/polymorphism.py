
# Polymorphism-many forms of a method
class Dog:
    def sound(self):
        print("woof!! woof!!")

class Cat:
    def sound(self):
        print("Meow! Meow!")


d = Dog()
d.sound()

c = Cat()
c.sound()