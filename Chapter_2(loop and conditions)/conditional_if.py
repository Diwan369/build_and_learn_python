
#  A program to perform multiple operations:

# Instructions to perform
print("Choose a number according to your need: ")
print("1. For adding two numbers.")
print("2. For adding n numbers.")
print("3. For multiplying two numbers.")
print("4. For multiplying n numbers.")
print("5. For dividing two numbers.")
print("6. For subtracting two numbers.")

# Input from users
num = int(input("What do you want to perform: "))

# Conditions(if_else ladder)
if num == 1:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(f"The sum of {a} and {b} is {a+b}\n\n\n")

elif num == 2:
    l = []
    a = int(input("Enter the total numbers you want to operate: "))
    for i in range(0,a):
        num = int(input("Enter the number: ")) 
        l.append(num)
    sum = 0
    for item in l:
        sum += item
    print(f"Sum of {a} given numbers is: {sum}\n\n\n")    

elif num == 3:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(f"The product of {a} and {b} is {a*b}\n\n\n")

elif num == 4:
        l = []
        a = int(input("Enter the total numbers you want to operate: "))
        for i in range(0,a):
            num = int(input("Enter the number: ")) 
            l.append(num)
        prod = 1
        for item in l:
            prod = prod * item
        print(f"Product of {a} given numbers is: {prod}\n\n\n") 
  
elif num == 5:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(f"The division of {a} by {b} is {a/b}\n\n\n")

elif num == 6:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(f"The difference of {a} and {b} is {a-b}\n\n\n")
    
else:
    print("Please provide proper instructions!")


