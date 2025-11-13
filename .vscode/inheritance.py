#child class acquiring members of parent class
#attributes and ..
#parent class/super class/base class
class Animal:
    isMammal = True


    def movement(self):
        print("Animal is moving")

#child class/Sub class/Derived class
class Duck(Animal):
    hasFeathers = True

    def swimming(self):
        print("Duck is swimming")

    def sound(self):
        print("Quacks!!!")   

class Cat:
    def meow(self):
        print("Meow!! Meow!! Meow!!")


#creating objects
a = Animal()

d = Duck()
d.movement()
print(d.hasFeathers)

c = Cat()

