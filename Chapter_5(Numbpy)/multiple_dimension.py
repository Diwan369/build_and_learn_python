from numpy import *

arr = array([
        [1,2,3,4,5,6],
        [2,3,1,3,5,4]
])

print(arr)
print(arr.dtype)
print(arr.ndim)
print(arr.shape)
print(arr.size)
arr2 = arr.flatten()
print(arr2)

arr1 = arr2.reshape(4,3)
print(arr1)
m = matrix(arr1)
print(m)