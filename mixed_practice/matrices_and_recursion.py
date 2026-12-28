from random import randint
import random
def fast_power(n, m):
    if m == 0:
        return 1

    half = fast_power(n, m // 2)

    if m % 2 == 0:
        return half * half
    else:
        return n * half * half

def transpose():
    data= [[1,2],
           [3,4]] 
    new = []
    row = []
    for x in range(len(data)) :
        row = []
        for y in range(len(data[x])):
            row.append(data[y][x])
        new.append(row) 
    for i in range(len(new)):
        print(new[i])

def add():
   A = [[1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12]]
   B = [ [10, 20, 30, 40],
        [50, 60, 70, 80],
        [90, 100, 110, 120]]
   new = []
   row = []
   for x in range(len(A)):
       row = []
       for y in range(len(A[x])):
           row.append(A[x][y] + B[x][y])
       new.append(row)
   for i in range(len(new)):
    print(new[i]) 


def sym():
    data = [[1, 2, 3, 4],
        [2, 5, 6, 7],
        [3, 6, 8, 9],
        [4, 7, 9, 10]]
    new = []
    row = []
    for x in range(len(data)):
        row = []
        for y in range(len(data[x])):
            row.append(data[y][x])
        new.append(row)
    if new == data:
        print("symmetrical")
    else:
        print("not symmetrical")


def reorder():
    data = [[5, 2, 3],
            [1, 1, 1],
            [4, 4, 4],
            [2, 3, 1]]
    smallest = 100000
    new = []
    row = []
    smallestrow = 0
    total = 0
    for x in range(len(data)):
        total = 0
        for y in range(len(data[x])):
            total += data[x][y]
        new.append(total)
    print(new)
    while len(new) > 0:
        smallest = new[0]
        for i in range(len(new)):
            if new[i] < smallest:
                smallest = new[i]
                smallestrow = i
            else:
                if i == 0:
                    smallestrow = 0
        new.pop(smallestrow)
        row = data.pop(smallestrow)
        data.append(row)
    print(data)

def fact(num):
    if num < 2:
        return 1
    else:
        return num * fact(num - 1)

def sumrec(num):
    if num < 0:
        return 0
    else: 
        return num + sumrec(num-1)

def pattern_sum_rec(n):
    if n < 1:
        print()
        return 0
    i = int(random.random() * 10)
    total = pattern_sum_rec(n-2)
    if (i + n) % 3 != 0:
        print(n, end=" ")
        total += i * n
    return total
random.seed(42)
print("pattern_sum(10):")
print(pattern_sum_rec(10))
print()
random.seed(42)
print("pattern_sum_rec(10):")
print(pattern_sum_rec(10))
