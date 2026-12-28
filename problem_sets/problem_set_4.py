def gcd3():
    x = int(input("whats ur input : "))
    y = int(input("whats ur input : "))
    z = int(input("whats ur input : "))
    i = 1
    while i <= x :
        if x % i == 0 and y % i == 0 and z % i == 0 :
            gcd = i
        i += 1
    print("gcd of three numbers is", gcd)        

def patterns():
    x = int(input("whats the big boi : "))
    while x >= 1:
        for i in range(x):
            print("*", end="")
        print()
        x -= 1

def patterns2():
    x = int(input("whats the big boi : "))
    i = 0
    while x >= 1:
        if i > 0:
            for y in range(i):
                print(" ", end="")
        for z in range(x):
            print("*",end="")
        print() 
        i += 1   
        x -=1    

def pattern3():
    x = int(input("whats the big boi : "))
    i = 1
    while i <= x:
        for y in range(i):
            print("*",end="")
        print() 
        i += 1

def pattern4():
    x = int(input("whats the big boi : "))
    comp = x
    temp = 3
    i2 = (x//2) - 1
    i = 0         
    while x >=1 :
        if i > 0:
            for z in range(i):
                print(" ", end="")     
        for y in range(x):
            print("*", end="")
        if i > 0:
            for z in range(i):
                print(" ", end="")     
        print()
        i +=1 
        x -= 2
    while temp <= comp:
        if i2 > 0:
            for a in range(i2):
                print(" ", end="")     
        for b in range(temp):
            print("*", end="")
        if i2  > 0:
            for c in range(i2):
                print(" ", end="")     
        print()
        i2 -=1 
        temp += 2

            
def primes():
    n = int(input("How many prime numbers? "))
    count = 0
    num = 2
    while count < n:
        i = 2
        prime = True
        while i < num:
            if num % i == 0:
                prime = False
                break
            i += 1
        if prime:
            print(num)
            count += 1
        num += 1

def equation():
    x = 1
    y = 2
    eq = 0
    while x < 12 and y < 13:
        i = 1
        fact = 1
        while i <= x:
            fact *= i
            i +=1
        eq += fact/y
        x +=2
        y +=2 
    print(eq)

def equation2():
    x = 1
    y = 2
    eq = 0
    while x<12 and y<13:
        eq += x/y
        x += 2
        y += 2
    print(eq)

def pattern():
    num = 1
    for x in range(1, 5):
        for i in range(x):
            print(num, end="")
            num += 1
        print()
