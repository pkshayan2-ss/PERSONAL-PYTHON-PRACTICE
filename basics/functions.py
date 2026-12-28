import math
def findodd ():
    n = []
    for x in range(10):
        if x % 2 == 0 : # x != 0 for odd numbers
            if x == 0 : # not req for odd numbers
                x = x 
            else :
                n.append(x)
        else :
            x = x
    return n        
print (findodd())        

# fixed + arbitary parameters

def group (teamname,*members):
    print (teamname)
    for c in members:
        print (c)
group ("team one", "player1","player2","player3")


# create a dictionary for parameters

def latestphone (phone):
    if phone == "iphone 17":
        print ("latest device")

my_dict = {"phone" : "iphone 17"}
latestphone (**my_dict)


# factorial

def fact (n):
    total = 0
    for x in range (n+1):
        if x == 1:
            total = x
        else :
            total *= x
    print (total)            

fact (6)    

#github exercise

def addall(*num):
    total = 0
    for x in num :
        total += x
    print (total)
addall (1,2,4,66,5,7,88)        

#solve a quadratic equation
def solvequad(a,b,c):
    disc = b**2 - 4*a*c
    x1 = (-b + (math.sqrt(disc)))/(2*a)
    x2 = (-b - math.sqrt(disc))/(2*a)
    print (int(x1),int(x2))

solvequad(a = 1,b = -7, c = 12)    

def printlist (list):
  for x in list:
      print (x)    
printlist(["hi","my","name","is","shayan"])      

# reverse an array 
def reverse (list2):
    print (list2[::-1])
reverse([1,2,4,5,6])    

# reverse array (w loops)
def reverse2 (list3):
    r = []
    for x in list3[::-1]:
        r.append(x)
    print (r)
reverse2([1,2,3,4,5,67,7,43])    

# remove item from a list (.append(item), .remove(item), .pop(index))
def removal (array, item):
    for x in array :
        if x == item :
            array.remove(item)
    print (array)        
removal(['Potato', 'Tomato', 'Mango', 'Milk'], "Mango")    

#even odd count
def count (n):
    ecount = 0
    ocount = 0
    for x in range (n):
        if x % 2 == 0:
            ecount += 1
        else:
            ocount += 1
    print ("ecount =", ecount)
    print ("ocount =", ocount)            
count(100)

#factorial (again)
def fact(n):
    fact = 0
    for x in range (n+1):
        if x == 1:
            fact = x
        else:
            fact *= x
    print (fact)            
fact(7)    

# default greet
def greet (*name):
    if not name :
        print ("hello guest")
    else :
        print ("hello", name)

greet()           

#check prime
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

#gpt prob
def statsana(num):
    total = 0
    high = 0
    even = 0
    odd = 0
    low = 9999
    if num < 0:
        num = abs(num)
    print("number of digits are",len(str(num)))    
    for char in str(num):
        total += int(char)
        if int(char) > high :
            high = int(char)
        if int(char) < low:
            low = int(char)
        if int(char) % 2 == 0:
            even += 1
        else :
            odd += 1
    print("number of even digits is", even)
    print("number of odd digits is", odd)
    print("highest : ", high)
    print("lowest", low)
statsana(1456789)              

#number game
def game(num):
    product = 1
    total = 0
    if num > 0:
        print("positive")
    else :
        print("negative")
        num = abs(num)   
    print("number of digits in number is", len(str(num)))
    for char in str(num):
        product *= int(char)
        total += int(char)
    print("prodcut :", product)
    print("sum :", total)
    if product % total == 0:
        print("product is a multiple of sum")
    else:
        print("not a multiple")
   



num = [(1,2,4),
       (34,637,3628),
       (1,2,4,5),
       (23,4,67,8)]
high = 0
low = 999999

for row in num:
    for n in row:
        print(n, end = " ")
        if n > high :
            high = n
        if n < low :
            low = n
    print()        
print("highest is", high)
print("lowest is", low)

numpad = [(1,2,3),
          (4,5,6),
          (7,8,9),
          ("*",0,"#")]
for row in numpad :
    for n in row:
        print(n,end = " ")
    print()
