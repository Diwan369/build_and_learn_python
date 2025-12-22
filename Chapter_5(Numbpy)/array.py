# Known size of the array
from array import *

vals = array('i',[5,9,8,7,-6,54,3] )

print(vals)
print(max(vals))
print(min(vals))
rev = vals.reverse()  # Reversing the value
print(vals.buffer_info()) # Returns memory_address, number_of_elements
print(rev)

for i in range(7):
    print(vals[i], end="")


newarr = array(vals.typecode, (i ** 2 for i in vals)) 
'''
array = declaring array, 
vals.typecode = data type, 
(i ** 2 for i in vals)) = take every element of array_vals and squares it

'''

print(newarr)


