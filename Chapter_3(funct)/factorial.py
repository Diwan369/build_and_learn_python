# function to calculate factorial
def fact(num):
    if num == 1 or num ==0:
        return 1
    else:
        return num * fact(num-1)
    
#  Passing value of n in the function to process
inp1 = int(input("Enter the number to find the factorial of: "))
result = fact(inp1)

# Displaying the value returned by the function
print(result)

