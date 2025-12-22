# Defining function
def simple():
    f = lambda x: x*x
    print(f(5))
    

num = [1,2,3,4,2,1,23,3,3]

# Using Filter:
odd = list(filter(lambda n : n%2!=0, num))
even = list(filter(lambda n : n%2==0, num))
print(even)
print(odd) 

# Using List:
double = list(map(lambda n: n*2, odd))
print(double)

single = list(map(lambda n : n/2, even))
print(single)

# Using reduce:
from functools import reduce
add = reduce(lambda a,b: a+b, single)
print(add)
