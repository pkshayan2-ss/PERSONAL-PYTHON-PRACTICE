def sum(num):
    total = 0
    if num < 0 :
        num = abs(num)
    while num > 0:
        digit = num % 10
        num = num // 10
        total += digit
    print(total)          

def numstats(num):
    even = 0
    odd = 0
    high = 0
    count = 0
    low = 99999
    if num < 0:
        num = abs(num)
    while num > 0:
        digit = num % 10
        num = num //10
        count += 1
        if digit % 2 == 0:
            even += 1
        else :
            odd += 1
        if digit > high :
            high = digit
        if digit < low :
            low = digit
    print(even)
    print(odd)
    print(high)
    print(low)
    print(count)


def unique(num):
    uni = True
    while num >0:
        digi = num % 10
        remaining = num //10
        while remaining > 0:
            check = remaining % 10
            if check == digi :
                uni = False
                break
            remaining = remaining //10
        if uni == False:
            break   
        num = num //10 
    if uni:
        print("unique num")
    else:
        print("not unique")            

def rev(num):
    rever = 0
    check = num
    while num > 0:
        digi = num % 10
        num = num //10
        rever = rever * 10 + digi
    if check == rever:
        print("palindrome")
    else:
        print("not a palindrome")    

#everythang tgt
def final(num):
    unique = True
    total = 0
    even = 0
    odd = 0
    rever = 0
    count = 0
    high = 0
    low = 99999
    palcheck = abs(num)
    if num > 0 :
        print("positive")
    else:
        print("negative")
        num = abs(num) 
    while num > 0:
        digi = num % 10
        remain = num //10
        while remain >0:
            check = remain % 10
            if check == digi :
                unique = False
                print("number not unique")
                break
            remain = remain//10
        if unique:
            print("unique num")  
        num = num //10
        rever = rever*10 + digi
        if digi > high :
            high = digi
        if digi < low :
            low = digi 
        total += digi    
        if digi % 2 == 0:
            even += 1
        else : 
            odd += 1
        count+=1            
    if rever == palcheck:
        print("palindrome")
    else: 
        print("not palindrome")
