# defining functions

# function for adding two numbers
def sum_2():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print(f"The sum of {num1} and {num2} is {num1+num2}\n\n\n")

# function for adding n given numbers
def sum_n():
    l = []
    num1 = int(input("Enter the total numbers you want to operate: "))
    for i in range(0,num1):
        num = int(input("Enter the number: ")) 
        l.append(num)
    sum = 0
    for item in l:
        sum += item
    print(f"Sum of {num1} given numbers is: {sum}\n\n\n") 

# function for multiplying two numbers
def mul_2():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print(f"The product of {num1} and {num2} is {num1*num2}\n\n\n")

# function for multiplying n inputted numbers
def mul_n():
        l = []
        num1 = int(input("Enter the total numbers you want to operate: "))
        for i in range(0,num1):
            num = int(input("Enter the number: ")) 
            l.append(num)
        prod = 1
        for item in l:
            prod = prod * item
        print(f"Product of {num1} given numbers is: {prod}\n\n\n") 

# function for dividing numbers
def div():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print(f"The division of {num1} by {num2} is {num1/num2}\n\n\n")

# function for subtracting two numbers
def sub_2():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print(f"The difference of {num1} and {num2} is {num1-num2}\n\n\n")
    
# Instructions for user

print("Choose a number according to your need: ")
print("1. For adding two numbers.")
print("2. For adding n numbers.")
print("3. For multiplying two numbers.")
print("4. For multiplying n numbers.")
print("5. For dividing two numbers.")
print("6. For subtracting two numbers.\n")

# Taking instructions from users
inp1 = int(input("What do you want to perform: "))
print("\n")

# matching with the available instructions
match(inp1):
    case 1: sum_2()
    
    case 2: sum_n()
    
    case 3: mul_2()
    
    case 4: mul_n()
    
    case 5: div()
    
    case 6: sub_2()
    
    case _: print("Please provide proper instructions..!")
    

       
