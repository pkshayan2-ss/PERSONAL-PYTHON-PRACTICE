# uses time complexity 2^n

def add_one(num):
    flag = False
    while not flag :
        if num >= 9:
            flag = True
            return num + 1

        else :
            total = num + 1
            print(total)

        return add_one(total)    
 
def factorial (num):
    if num == 1:
        return 1
    else :
        return num * factorial(num-1)

def fib(month):
    if month == 1 or month == 0 :
        return 1
    else :
        return fib(month - 1) + fib(month - 2)



#memoizating on fibonacci
#memoization decreases time complexity (exponentially)
def memo (m,d):
    if m == 0 or m == 1:
        return m
    if m in d :
        return d[m]
    else:
        d[m] = memo(m-1,d) + memo(m-2,d)
        return d[m]

  


def fact(num,d):
    if num == 1 or num == 0 :
        return 1
    else:
        d[num] = num * fact(num-1,d)
        return d[num]


def list_sum(nums):
    if len(nums) == 1:                  
        return nums[0]
    if len(nums) == 0:
        return 0 
    return nums[0] + list_sum(nums[1:])

def countdown(n):
    if n == 0:          
        print("Liftoff!")
    else:
        print(n)
        countdown(n-1)

def reverse(word):
    if len(word) == 1:
        print(word, end="")
    else:
        print(word[-1], end="")
        reverse(word[:-1])


def power(num,exp):
    if exp == 0:
        return 1
    else:
        return num * power(num,exp-1)

def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])


def count(num):
    if len(str(num)) == 1:
        return 1
    else:
        return 1 + count((num // 10))

def countx(nums, target):
    if nums == []:
        return 0
    if nums[0] == target:
        return 1 + countx(nums[1:], target)
    return countx(nums[1:], target)

def fib(n):
    if n == 0:
        return 0
    if n == 1:
        return 1 
    return fib(n- 1) + fib(n - 2)

def binrarysearch(list, target, low,high):
    if low > high :
        return -1
    mid = (low + high)//2
    if list[mid] == target:
        return mid
    elif list[mid] > target:
        return binrarysearch(list, target, low, mid -1)
    else:
        return binrarysearch(list,target,mid +1, high)

def hanoi(n, source, target, spare):
    if n == 1:
        print("move 1 from", source, "to", target)
        return
    hanoi(n-1, source, spare, target)
    print("move disk", n, "form", source, "to", target)
    hanoi(n-1, spare, target, source)
hanoi(3,"a","b","c")
def binary_strings(n):
    if n == 0:
        return [""]
    shorter = binary_strings(n - 1)
    result = []
    for s in shorter:
        result.append("0" + s)
    for s in shorter:
        result.append("1" + s)
    return result

def hanoi(n, source, target, spare):
    if n == 1:
        print("move disk 1 from", source, "to", target)
        return
    hanoi(n-1,source, spare,target)
    print("move", n,"from", source,"to", target)
    hanoi(n-1,spare,target,source)       

def GCD(num1,num2):
    if num2 == 0:
        return num1
    return GCD(num2, num1%num2)

def gcd(a,b,c):
    if c == 0:
        return b
    return gcd(b,a%b,b%c)

def sum(num):
    if num < 10:
        return num
    return num + sum(num//10)
print(sum(1357))
