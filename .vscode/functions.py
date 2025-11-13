#functions/method-block of code that performs a task within a program

#1.standard library functions/Inbuilt-Functions - already exists

y = max(45, 89, 67, 50)
print("the maximum value is", y)

x = min(70, 56, 89, 24, 11)
print("the minimum value is ",x)

print()
#2. User defined functions - created and defined by the user

def greeting():
    print("Hello World!!")

greeting() #calling a function


#parameters/variables and Arguments/value
def add(num1, num2):
    print(num1 + num2)

add(34, 55)  

print()

def student(name,age,course,gender):
    print(name,age,course,gender)

student("james",20,"Web development","male")
student("mary",22,"cyber sec","female")    
