

number = -5 #integer
second = 56.78 #float
greeting = "hey hey" #string
ispythonfun = True #Boolean


#Data structures - Mulitple values stored in a single container

language = ["Python","PHP","Kotlin"] #array - similar datatypes
cars = ["Toyota","Mercedes","BMW","Nissan"]#List-ordered and changeable
fruits = ("banana","orange","apple","pineapple")# Tuple - ordered and unchangeable
countries = {"Kenya","Germany","France","Italy"}#Set- unordered and unchangeable
studentinfo = {

    "name" : "Kevin Prinz",
    "age"  :   20,
    "nationality" : "Kenyan",
    "course"   : "Web development"
}#dictionary key -value pair

print(number)
print(second)
print(greeting)
print(ispythonfun)
print(cars)
print(fruits)
print(countries)
print(studentinfo)
print("The student course is ",studentinfo["course"])


#typecasting-coverting one data type to another
print(float(number))
print(int(second))

