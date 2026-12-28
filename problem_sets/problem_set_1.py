# 1
def stupid():
    x = int(input("enter x : "))
    y = int(input("enter y : "))
    z = int(input("enter z : "))
    if z == 0 :
        z = 1
    w = x**2 + y**2 - 2*x*z + x+y/z
    print(w)

#2
def prob(a,b):
    x = (a+b)*(a+b)
    y = (a-b)*(a-b)
    z = a**2 - b**2
    print(x)
    print(y)
    print(z)
  

#3
def reverse():
    name = input("enter name : ")
    flip = name [::-1]
    print(flip)

 

#4
def gpa():
    gpa1 = int(input("enter gpa : "))
    gpa2 = int(input("enter gpa : "))
    gpa3 = int(input("enter gpa : "))
    gpa4 = int(input("enter gpa : "))
    array = [gpa1, gpa2,gpa3,gpa4]
    print(max(array))
    print(min(array))

#5
def highlow():
    num = input("enter num: ")
    high = 0
    low = 9

    if len(num) != 5:
        print("error")
    else:
        for x in range(len(num)):
            if int(num[x]) > high:
                high = int(num[x])

            if int(num[x]) < low:
                low = int(num[x])

        print(high)
        print(low)

#6
def salary():
    sal = int(input("enter salary : "))
    if sal > 80000:
        sal = sal*(0.85)
        print ("salary afer 15% tax is ", sal)
    else :
        sal = sal*(0.93) 
        print("salary after 7% tax is ", sal)   

#7
def bill():
    units = int(input("enter number of units : "))
    if units < 0:
        units = abs(units)
    if units > 200 :
        bil = (100*10)+(100*15)+((units - 200)*20)
    elif units > 100:
        bil = (100*10) + ((units - 100)*(15))
    else :
        bil = units * 10        
    if bil > 5000:
        bil = bil * 1.10
    if bil > 4000:
        bil = bil * 1.08
    if units > 500:
        bil += 500         

#8 
def atm():
    balance = int(input("whats urs balance : "))
    amount = int(input("how much do u wanna withdraw : ")) 
    if amount % 500 == 0 and amount <= 50000 and (balance - amount) >= 1000 :
        print("approved transaction")
    else :
        print("rejected")

#9
def triangle (a,b,c):
    if a + b > c and a + c > b and b + c > a:
        if a == b and b == c :
            print("equilateral triangle is formed")
        elif  a == b or c == b or a == c : 
            print("isosceles triangle is formed") 
        else :
            print("scalene is formed")
    else :
        print("triangle aint formed")            
      

#10
def ai():
    attendance = int(input("whats ur attendance : "))
    feepaid = input("have u paid ur fees : ")
    dc = input("have u recieved a dc before : ")
    if attendance >= 75 and feepaid == "1" and dc == "0" :
        print("allowed")
    elif attendance < 75 and feepaid == "0":
        print("not allowed, fees and attendance problem")        
    elif dc == "1":
        print("not allowed : DC prh gai")    
    elif attendance < 75 : 
        print ("not allowed : attendance low")
    else:
        print("not allowed : fees not paid")

#11
def thrcheck():
    num = int(input("whats the number : "))
    hundreds = num // 100 
    tens = (num // 10) %10
    units = num % 10
    print ("hundreds : ", hundreds)
    print("tens : ",tens)
    print("units : ", units)
    if hundreds == units :
        print("palindrom : yes")
    else : 
        print("palindrom : no")
    if hundreds != tens and tens != units and hundreds != units:
        print("different : yes")
    else :
        print("different : no")  
    if hundreds > tens and hundreds > units:
        print("highest is", hundreds)
    #and so on                 

#GPT PROBLEM
def fourcheck():
    num = int(input("whats ur number : "))
    if num >= 1000 and num <= 9999:
        print("4 digit : yes")
        thousands = num // 1000
        hundreds = (num // 100) % 10
        tens = (num // 10)%10
        units = num % 10
        print(thousands)
        print(hundreds)
        print(tens)
        print(units)
        print(hundreds+tens+thousands+units)
        if thousands == units :
            print("first and last are equal")
        else :
            print("first and last not equal")   
        if thousands != hundreds and hundreds != tens and tens != units and thousands != units:
            print("all digits are dif")
        else :
            print("all are not dif")         
    else : print("not a four digit")    

#GPT problem 2 (same as the problem set question)
def numberanalysis(num):
    high = -11111
    low = 99999
    if (num >= 100 and num <= 999) or (num >= -999 and num <= -100):
        num = abs(num)
        print ("is a three digit number")    
        hund = num // 100
        ten = (num // 10) %10
        unit = num % 10
        sum = hund + ten + unit
        array = [hund, ten, unit]
        for x in range (3):
            if array[x] > high :
                high = array[x]
            if array[x] < low:
                low = array[x]
        if hund == unit :
            print("palindrome")
        else:
            print("not a palindrome")       
        if hund != unit and unit != ten and ten != hund:
            print("all different num")
        else :
            print("all arent dif")
        print("the sum is", sum)    
        print("highest is", high)
        print("lowest is", low)
    else:
        print("wrong number, input a three digit number please.") 
                                
numberanalysis(-583)


#password check
def password(passw):
    for char in passw:
        if passw.count(char) > 1:
            unique = 1 #just trying
        if char >= "a" and char<= "z":
            lcase = 1
        if char >= "A" and char<= "Z":
            ucase = 1
        if char >= "0" and char <= "9":
            digi = 1
        if char == " ":
            space = 1    
    if len(passw) < 8 :
        return ("incorrect pass")
    else:
        if lcase == 1 and ucase == 1 and digi == 1 and space == 0 and unique == 1:
            return("password is permitted and unique ") #unique statement not required
        else :
            return("not permitted")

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
        digit = int(char)
        total += digit
        if digit > high :
            high = digit
        if digit < low:
            low = digit
        if digit % 2 == 0:
            even += 1
        else :
            odd += 1
    print("number of even digits is", even)
    print("number of odd digits is", odd)
    print("highest : ", high)
    print("lowest", low)
statsana(1456789)
