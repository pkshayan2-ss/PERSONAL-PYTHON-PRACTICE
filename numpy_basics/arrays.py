import numpy as np

letters = np.array([
    [['a','b','e'], ['c','d','e']],
    [['e','f','e'], ['g','h','e']],
    [['i','j','k'], ['l','m','m']]
])
print(letters.shape)
print(letters.ndim)
print(letters[0,1,2])

letters2 = np.array([[1,2,3],[4,5,6],
                     [7,8,9],[10,11,12]])
print(letters2[3,2])
print(letters[0,0,1] + letters[0,0,2] + letters[0,1,1])
