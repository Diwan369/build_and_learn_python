from numpy import *

arr1 = array([2,3,4,5,6,43,121,1])
arr2 = arr1 #Change in arr1 also changes in arr2
arr3 = arr1.copy() #Change in arr1 doesn't change in arr2
arr4 =  arr1.view() # arr4 shares the same underlying data with arr1

print(arr1, id(arr1))
print(arr2, id(arr2))
print(arr3, id(arr3))
print(arr4, id(arr4))