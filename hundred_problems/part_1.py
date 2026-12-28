def three():
    num = int(input("enter num: "))
    hundred = num //100
    tens = (num // 10) %10
    unit = num % 10
    print(hundred)
    print(tens)
    print(unit)

def pal():
    reverse = 0
    num = int(input("enter num : "))
    check = num
    while num > 0:   
        digit = num % 10
        reverse = reverse*10 + digit
        num = num // 10
    if reverse == check :
        print("palindrome")
    else :
        print("not palindrom")        

def calc():
    num1 = int(input("enter num1: "))
    op = input("whats the operation")
    num2 = int(input("enter num2: "))
    if op == "*":
        print(num1 * num2)
    elif op == "/":
        if num2 == 0:
            print("crashed")
    elif op == "+":
        print(num1 + num2)
    elif op == "-":
        print(num1 - num2)

def bonus():
    salary = float(input("whats ur salary : "))
    if salary < 50000:
        print("ur salary after bonus is : ", int(salary*1.05))
    elif salary <100000:
        print("ur salary after bonus is : ", int(salary*1.08))
    else:
         print("ur salary after bonus is : ", int(salary*1.12))

def parking(hours):  
    if hours <= 2:
        fine = 100
    elif hours <= 5:
        fine = 100 + (50*(hours - 2)) + 100
    else:
        fine = 350 + 250 + 80*(hours - 5)
    print("ur fine is : ", fine)           

def days():
    month = int(input("what month : "))
    if month < 0 or month > 12:
        print("nah mate")
    elif month % 2 == 0:
        if month == 2:
            year = int(input("what year is it? "))
            if year % 4 == 0 or year % 400 == 0:
                print("leap year, 29 days")
            else:
                print("30 days")    
        else:
            print("30 days")
    else :
        print("31 days")                

def large(a,b,c,d):
    array = [a,b,c,d]
    largest = 0
    smol = 9999
    for x in range(4):
        if array[x] > largest:
            largest = array[x]
        if array[x] < smol:
            smol = array[x]

    print(largest, smol)       

def time(hour, min):
    if hour >= 0 and hour <= 23 and min >= 0 and min <= 59:
        print("valid")
    if hour < 12 and hour > 4:
        print("morning")
    elif hour < 17 :
        print("afternoon")
    elif hour < 21:
        print("evening")                 

def four(num):
    thousands = num // 1000
    hundreds = (num // 100)%10
    tens = (num // 10)%10
    unit = num % 10 
    print(thousands)
    print(hundreds)
    print(tens)
    print(unit)
    if thousands != hundreds and hundreds != tens and tens != unit and thousands != unit:
        print("all are unique")
    else :
        print("not unique")    

def rev(word):
    reverse = ""
    if len(word)!= 5 :
        print("nah mate")
    if word[0] == word[len(word) - 1]:
        print("ye")
    for x in range (len(word) - 1,-1,-1):
        reverse += word[x]    
    print(reverse)     

def middle(word):
    if len(word) % 2 == 0 :
        print("error")
    else :
        mid = word[((len(word) % 2) + (len(word)//2)) -1]
        print(mid)    

def approx(a,b):
    if a-b < 0.2 or a-b < -.2:
        print("approx equal")


# HARD
def tax():
    income = int(input("whats ur annual income : "))
    if income <= 600000:
        print("no tax")
    elif income <= 1200000:
        tax = (income-600000)-(income - 600000)*.95
        print("tax is : ", tax)
        print("income after tax is,", income - tax) 
        
def grade(quiz, lab, midterm, final):
    grades = (((quiz/100) * 10)+((lab/100) * 25)+((midterm/100) * 25)+(final/100)* 40)
    print(grades)
   

def AC(temp, hum, occ):
    if hum < 0 or hum > 100:
        print("invalid humidity")
    else :
        if not occ :
            print("AC OFF")
        elif occ and temp > 30 :
            print("AC HIGH") 
        elif occ and temp >= 25 and temp <= 30 and hum > 70 : 
            print("AC MEDIUM")       
        elif hum <= 70 and  occ and temp >= 25 and temp <= 30 :
            print("AC LOW")
        elif temp < 25:
            print("AC OFF")

def battery(perc, temp,charger):
    if perc > 100 or perc < 0:
        print("invalid battery")
    else:
        if not charger :
            print("not charging")
        elif temp > 45 or temp < 0:
            print("charging blocked due to temperature") 
        elif perc >= 95:
            print("battery enough")
        elif perc < 20 :
            print("fast charging")
        else:
            print("normal charging")

def currency ():
    pkr = int(input("enter amount in pkr : "))
    cur = input("which currency to change to : ")
    if cur.lower() == "usd" :
        print("AMOUNT IN USD IS :", pkr/280)
    elif cur.lower() == "eur":
        print("amount in euros is", pkr/305) 
    else :
        print("amount in pounds is", pkr/355)

def taxi (distance,peak, air):
    if distance <= 2:
        fare = 200 
    elif distance <= 10:
        fare = 200 + ((distance-2)*50)
    else :
        fare = 600 + ((distance - 10)*70) 
    if peak : 
        fare *= 1.2
    if air :
        fare += 500
    print("ur total fare is :", int(fare))    

def hotel(nights, type, weekend):
    if type == "standard":
        price = 8000 * nights
    elif type == "deluxe" :
        price = 12000*nights
    else :
        price = 20000*nights 
    if weekend:
        price *= 1.15
    if nights > 5:
        price *= 0.9
    print ("ur total price for ur vacation is :", int(price))                   

def fivecheck():
    num = int(input("enter 5 digit number : "))
    high = 0
    smol = 9999
    if num < 0 :
        num = abs(num)
    check = num    
    reverse = 0
    if num >= 10000 and num <= 99999:
        print("valid number")
    digit1 = num // 10000
    digit2 = (num //1000)%10
    digit3 = (num //100)%10    
    digit4 = (num // 10)%10
    digit5 = num % 10
    while num > 0:
        digi = num % 10
        reverse = reverse*10 + digi
        num = num // 10
        if digi > high :
            high = digi
        if digi < smol:
            smol = digi    
    if reverse == check :
        print("its a palindrome")
    else:
        print("not a pal")    
    print(digit1)
    print(digit2)
    print(digit3)
    print(digit4)
    print(digit5)
    print("smallest digi : ", smol)
    print("largest digi :", high)


def pin():
    code = input("whats ur pin code : ")
    for char in code :
        if code.count(char) == 4:
            print("weak pin")
    if int(code[0]) + int(code[1]) == int(code[2])+int(code[3]):
        print ("weak pin : sum issue")
    elif code == code[::-1]:
        print("weak pin : palindrome")    
    elif code == "0000":
        print("weak pin")
    else:
        print("strong pin")

def timeinc():
    hour = int(input("whats the hour : "))
    min = int(input("whats the min : "))
    if hour < 0 or hour > 23 or min > 59 or min < 0:
        print("invalid time")
    else:
        if min == 59 :
            if hour == 23:
                hour = "00"
                min = "00"
                print(hour + ":" + min)
            else :
                hour += 1
                min = "00" 
                print(hour, ":",min)   
        else :
            min += 1
            if len(str(min)) == 1:
                min = "0" + str(min)
            if len(str(hour)) == 1:
                hour = "0" + str(hour)    
            print(hour, ":", min)         

def timeconv():
    seconds = int(input("whats the time in seconds : "))
    hours= seconds // 3600
    min = (seconds-(3600*hours)) // 60
    sec = (seconds -(3600*hours)-(min*60))
    print(hours, ":", min, ":", sec)  

def valdate():
    day = int(input("what day is it : "))
    month = int(input("what month is it : "))
    year = int(input("what year is it : "))
    if day == 31:
        if month % 2 != 0:
                print("valid date")
        else:
            print("invalid")
    elif day == 30:
        if month == 2:
            if year % 4 == 0 or year % 400 == 0:
                print("invalid date, leap year, feb me sirf 29 days")
    else : 
        print("valid date")


def peicewise():
    x = float(input("whats the value of x : "))
                                                            #If x < 0: f(x) = x^2 + 2x + 1
                                                            #If x == 0: f(x) = 5
                                                            #If x > 0 and x != 2: f(x) = (x + 4) / (x - 2)
    if x < 0:
        y = x**2 + (2*x) + 1
        print("f(x) = ",y)
    if x == 0 :
        y = 5
        print("f(0)= ", y)
    if x >0 :
        if x == 2:
            print("undefined")
        else :
            y = (x+4)/(x-2) 
            print("f(x)= ", y)

def deter(a,b,c):
    if a == 0:
        print("invalid polynomial")
    det = b**2 - (4*a*c)
    if det > 0 :
        print("two distinct roots")
    elif det == 0 :
        print("one real root")
    else :
        print("no real roots")

def trianalysis(a,b,c):
    array = [a,b,c]
    high = 0
    if a+b > c and b+c > a and a+ c > b:
        print("valid triangle")
    else :
        print("invalid triangle")
    if a == b and b == c and c == a:
        print("equilateral")
    elif a != b and b != c and c != a:
        print("scalene")            
    else :
        print("isco trinagle")
    for x in range(3):
        if array[x] > high :
            high = array[x]
    print("largest side is", high)
    if a**2 == (b**2 + c**2) or b**2 == (a**2 + c**2) or c**2 == (b**2 + a**2):
        print("right angle triangle")
    else:
        print("not right")        


def passfail(ass, quiz, mid, final):
    agg = (ass * .15)+(quiz * .15)+(mid * .3)+(final * .4)
    if agg >= 50 :
        if mid >= 35:
            if final >= 40:
                print("pass")
            else :
                print("fail : final percentage isnt above 40")
        else :
            print("fail : couldnt go through to the finals, mid score is weak")
    else :
        print("fail")                    


def salarycalc(sal, ot, pr):
    otbonus = ot * 500
    print("ot bonus is", otbonus)
    if pr == 4:
        pbonus = sal * 0.05
        print("pbonus is", pbonus)
    if pr == 5:
        pbonus = sal * 0.1
        print("pbonus is", pbonus)
    gross = sal + pbonus + otbonus
    if gross <= 100000:
        net = gross * 0.95
        print("net salary is", net)
    else :
        net = gross * 0.90
        print("net salary is", net)


def access(badge, hour, floor, clearance,emer):
    if badge :
        if hour >= 8 and hour <= 18:
            if clearance == 1:
                if floor >= 1 and floor <= 5:
                    print("access given")
                else :
                    print("access denied : floor invalid")    
            elif clearance == 2:
                if floor >= 6 and floor <= 10:
                    if emer:
                        print("no access, emergency underway")
                    else :
                        print("acsess granted")
                else :
                    print("access denied : floor invalid")
            elif clearance == 3 :
                if floor >= 11 and floor<= 15:
                    if emer:
                        print("no access, emergency underway")
                    else :
                        print("acsess granted")
                else:
                    print("no access : floor invalid")        
            else:
                print("invalid clearance : no access")
        else:
            if clearance == 3:
                if emer :
                    print("access denied : emergency underway")
                else:
                    print("access granted")       
            else:
                print("access denied : clearance not enough")                   
    else:
        print("access denied")            

def vending(product, amount, avail):
    if product.upper() == "A" or product.upper() == "B" or product.upper() == "C":
        if product.upper() == "A":
            item = "water"
            price = 100
        elif product.upper() == "B":
            price = 180
            item = "juice"
        else :
            price = 250
            item = "coffee"
        if avail :
            if abs(amount) - price >= 0:
                print(item, "price was :", price, "you inserted:", abs(amount), "ur change is", abs(amount)-price)
                print("payment successful.")
            else:
                print("amount of money left is : ", abs(amount-price))
        else:
            print("out of stock, sorry.")
    else:
        print("invalid item.")        
vending("D", 250, True)
