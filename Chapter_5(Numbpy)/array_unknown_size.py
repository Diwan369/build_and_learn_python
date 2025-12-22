# Using array in python
from array import *

# Initializing an empty array
arr = array('i', [])

# Input size of array from the user
num = int(input("Enter the size of the array: "))
 
# for loop for taking the elements of array from the users  
for i in range(num):
    inp1 = int(input("Enter the values in array: "))
    arr.append(inp1)

# Displaying array
print(arr)

# Choice of user to search the element
choice = int(input("Enter the number to search: "))

# for loop for finding the element
ind1 = 0
for e in arr:
    if e == choice:
        print(f"The index for given number is: {ind1}")
        break
    ind1 += 1
    
else:
    print("Choice not found!")