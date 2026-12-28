def wordcount():
    data = input("whats ur data : ")
    count = 1
    for x in range(len(data)):
        if data[x] == " ":
            count += 1
    print("number of words in string is", count)

def rev():
    data = input("whats ur input : ")
    print("reverse is", data[::-1])

def odd():
    count = 1
    while count <= 20:
        if count % 2 != 0:
            print(count)
        count += 1

def revmult():
    count = 100
    while count >= 20 :
        if count % 3 == 0:
            print(count)
        count -= 1

def factor():
    x = int(input("whats ur x : "))
    y = int(input("whats ur y : "))
    i = 1
    count = 0
    while i <= x or i <= y:
        if x % i == 0 and y % i == 0:
            count += 1
        i += 1    
    print("number of commmon factors are", count)

def prime():
    x = int(input("whats ur input : "))
    i = 2
    check = False
    while i < x:
        if x % i == 0:
            check = True
            break
        else:
            i += 1    
    if check :
        print("not prime")
    else :
        print("prime number")

def gcd():
    x = int(input("whats ur x : "))
    y = int(input("whats ur y : "))
    i = 1
    while i < x or i < y:
        if x % i == 0 and y % i == 0:
            gcd = i
        i += 1
    print("gcd is", gcd)

def sums():
    check = False
    psum = 0
    nsum = 0
    largest = 0 
    largest2 = 0
    y = 9876543456787654567654567654567
    dup = " "
    while not check:
        x = int(input("whats ur input : "))
        if x == y:
            dup += str(y) + ","
        y = x
        if x == 0:
            check = True
            break
        elif x > 0:
            psum += x
        else:
            nsum += x
        if x > largest :
            largest2 = largest
            largest = x    
    print("sum of all positive numbers is", psum)
    print("sum of all negative numbers is", nsum)
    print("second largest is", largest2)
    print("duplicates are", dup)

def alter():
    data = input("whats ur word : ")
    i = 1
    while i < len(data):
        print(data[i], end="")
        i += 2

def upper():
    data = input("whats ur string : ")
    i = 0
    while i < len(data):
        if data[i] >= "A" and data[i] <= "Z":
            print(data[i],end="")
        i += 1

def ulta():
    data = input("whats ur string : ")
    i = 0
    ul = ""
    while i < len(data):
        if data[i] >= "a" and data[i] <= "z":
            ul += chr(ord(data[i]) - 32)
        elif data[i] >= "A" and data[i] <= "Z":
            ul += chr(ord(data[i]) + 32)
        else:
            ul += data[i]
        i += 1    
    print("ulta :", ul)      

def vowels():
    count = 0
    data = input("whats ur string : ")
    x = 0
    while x < len(data):
        if data[x] == "a" or data[x] == "e" or data[x] == "i" or data[x] == "o" or data[x] == "u" :
            count += 1
        x += 1    
    print("vowels :", count)
