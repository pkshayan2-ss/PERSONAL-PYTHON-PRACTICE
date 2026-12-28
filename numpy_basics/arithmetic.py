import numpy as np

#basic operations
array = np.array([1,2,3,4])
print(array + 2)
print(array * 4)
print(array ** 3)
print(np.sqrt(array))

#rounding numbers
array2 = np.array([1.2,2.5,5.8,2.9])
print(np.round(array2))
print (np.floor(array2))
print(np.ceil(array2))

#find out area of circles of given radii
radii = np.array([1,2,3,4,5])

area = np.pi * (radii ** 2)
print(area)

#element wise operations

num1 = np.array([1,2,3,4])
num2 = np.array([5,6,7,8])
print(num1 * num2)
print(num1 + num2)
print(num1 ** num2)

#comparison of scores
scores = np.array([24,12,31,100])
print(scores == 100)

scores [scores < 20] = 0
print (scores)
