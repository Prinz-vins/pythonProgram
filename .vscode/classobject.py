#class -is a blueprint of an object
#object - is an instance of a class


class Employee:
    #Attributes/X-tICS/variables
    name = "jane"
    position = "HR"
    gender = "female"
    salary = 560000

    #Behaviour/Method/Fuction
    def movement(self):
        print("Employee is walking")

    def work(self):
        print("Employee is working") 



employee1 = Employee()  #this is creating an object/Instance of a class
print("Employee1 is a ",employee1.gender)
employee1.movement()

employee2 = Employee()
print(employee2.salary)

employee3 = Employee()

