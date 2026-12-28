import numpy as np
numbers = np.array([[1,2,3],
                    [4,5,6],
                    [7,8,9],
                    [10,11,12],
                    [13,14,15]])
#numbers[start:end:step]
print(numbers[-1:-4:-2])

#numbers[::, 0] means all rows and the first column

print(numbers[0:5:2,0])
