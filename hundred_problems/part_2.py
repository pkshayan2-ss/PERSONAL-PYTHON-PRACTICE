def passcheck():
    passw = input("whats ur password : ")
    if passw[0] >= "A" and passw[0] <= "Z" :
        if passw[len(passw) -1] >= "0" and passw[len(passw) -1] <= "9" : 
            if len(passw) == 8:
                print("valid password")
            else:
                print("invalid password")    
        else:
            print("invalid password")       
    else:
        print("invalid password")              

def swap():
    item = input("whats ur input :")
    if item[2] >= "A" and item[2] <= "Z":
        item = item[4] + item[1] + item[2] + item[3] + item[0]
    elif item[2] >= "a" and item[2] <="z":
        item = item[0] + item[3] + item[2] + item[1] + item[4]
    else :
        item = item[::-1]
    print("new item is : ", item)

def quads():
    x = int(input("whats the x cordinate : "))
    y = int(input("whats the y cordinate : "))
    if x == 0 and y == 0:
        print("origin")
    elif x > 0 and y > 0:
        print("first quadrant")
    elif x < 0 and y > 0:
        print("second quadrant")
    elif x < 0 and y < 0 :
        print("third quadrant")
    else :
        print("fourth quadrant") 

def duration():
    start = input("starting time : ")
    end = input("ending time : ")
    min1 = int(start[len(start) - 2] + start[len(start) - 1])
    min2 = int(end[len(end) - 2] + end[len(end)-1])
    if len(start) == 5:
        hour1 = int(start[0] + start[1])
    else:
        hour1 = int(start[0])
    if len(end) == 5:
        hour2 = int(end[0]+ end[1])
    else :
        hour2 = int(end[0]) 
    totaldif = (hour2*60 + min2)-(hour1*60 + min1)
    hourdif = totaldif //60
    mindiff = totaldif % 60
    print("difference is", hourdif, "hours and", mindiff, "minutes")

def fare():
    dist = int(input("distance : "))
    peak = input("true or false : ") == "true"
    taxi = 150 + (45*dist)
    if peak :
        taxi *= 1.2
    print("ur fare is", int(taxi))    

def vehicle():
    vehvalue = int(input("vehicle value : "))
    vehage = int(input("vehicle age : "))
    age = int(input("driver age : "))
    premium = vehvalue*0.03
    if vehage > 5:
        premium += (vehvalue)*.01
    if age < 25:
        premium += vehvalue*.015
    print("premium : ", int(premium))

def season():
    month = int(input("whats the month : "))
    if month == 12 or month == 1 or month == 2:
        print("winter")
    elif month > 2 and month < 6:
        print("spring")
    elif month > 5 and month < 9:
        print("summer")
    else:
        print("autumn")

def pattern():
    data = input("whats ur input : ")
    if data[0] == data[1] and data[1] == data[2] and data[0] == data[2]:
        print("all same")
    elif data[0] != data[1] and data[1] != data[2] and data[0] != data[2]:
        print("all different")
    else:
        print("two same")

def timedif():
    date1 = input("whats the date : ")
    date2 = input("whats the second date : ")
    year1 = date1[len(date1)-4:]
    year2 = date2[len(date2)-4:]
    if len(date1) == 10:
        month1 = date1[3:5]
        day1 = date1[:2]
    elif len(date1) == 9 and date1[1] == "/":
        month1 = date1[2:4]
        day1 = date1[0]
    elif len(date1) == 9 and date1[1] != "/":
        month1 = date1[3]
        day1 = date1[:2]
    else:
        month1 = date1[2]
        day1 = date1[0]

    if len(date2) == 10:
            month2 = date2[3:5]
            day2 = date2[:2]
    elif len(date2) == 9 and date2[1] == "/":
            month2 = date2[2:4]
            day2 = date2[0]
    elif len(date2) == 9 and date2[1] != "/":
            month2 = date2[3]
            day2 = date2[:2]
    else:
            month2 = date2[2]
            day2 = date2[0]

    if year1 == year2:
        if month1 == month2:  
            if day1 == day2:
                print("same date")
            elif int(day1) > int(day2):
                print(date2,"is earlier")
            else:
                print(date1, "is earlier")    
        elif int(month1) > int(month2):
            print(date2, "is earlier")
        else:
            print(date1, "is earlier")            
    elif int(year1)> int(year2):
        print(date2, "is earlier")
    else:
        print(date1, "is earlier")    

def banktransfer():
    account = input("S or C : ")
    balance = int(input("whats ur balance : "))
    transfer = int(input("whats ur transfer ammount : "))
    if account == "s" and (balance - transfer) >= 5000:
        print("transfer accepted")   
    elif account == "c" and (balance - transfer)>= 2000:
        print("transfer accepted")
    else:
        print("transfer declined")

def scholarship():
    perc = int(input("whats ur percentage : "))
    income = int(input("whats ur family income : "))
    atten = int(input("whats ur attendance : "))
    dc = input("DC? ") == "yes"
    if perc >= 90 and income <=100000 and atten >= 85 and not dc:
        print("full scholarship")
    elif perc>= 80 and income <= 180000 and atten >= 80 and not dc:
        print("half scholarship")
    else:
        print("no scholly") 

def admisision():
    test = int(input("whats ur test score : "))
    testtotal = int(input("test total : "))

    perc = int(input("whats ur fsc score : "))
    perctotal = int(input("perc total : "))

    interv = int(input("interview score : "))
    intervtotal = int(input("interview total : "))

    docs = input("docs complete? ") == "yes"
    merit = ((test/testtotal)*50) + ((perc/perctotal)*40) + ((interv/intervtotal)*10) 
    if merit >= 75 and docs and test >= 50 and perc >= 50 and interv > 50:
        print("admitted to lums")
    else:
        print("rejected, sorry to inform")

def enc():
    first = input("whats ur first name : ")
    last = input("whats ur last name : ")
    year = int(input("any year : "))
    enc = ""
    sum = (year // 1000)+((year // 100)%10)+((year//10)%10)+(year % 10)
    enc += first[len(first)-2:] + last[:2] + str(sum) + str(len(first) + len(last))
    if sum % 2 == 0:
        enc = "#" + enc + "#"
    else:
        enc = "%" + enc + "%"
    print(enc)

def datever():
    ipdate = input("whats the date : ")
    check = False
    for x in range(8):
        if ipdate[x] >= "0" and ipdate[x] <= "9":
            check = True
    day = int(ipdate[:2])
    month = int(ipdate[2:4])
    year = int(ipdate[4:])
    print(day)
    print(month)
    print(year)
    if check :
        if (year % 4 and year % 100 != 0) or year % 400:
            if month == 2:
                if day > 29:
                    print("invalid date")
                else:
                    print("valid date")                
        else : 
            if month > 12 or month < 1:
                print("invalid month")
            else:
                if day > 31 or day < 0:
                    print("invalid date")
                else:
                    print("valid date")
    else:
        print("invaid date")                

def checksumid():
    id = int(input("whats ur id: "))
    n = 0
    checksum = 0
    while n < 6:
        checksum += int(str(id)[n])* (n+1)
        n += 1
    if checksum % 10 == int(str(id)[len(str(id))-1]):
        print("valid id")
    else :
        id = str(id)
        id = id[0] + id[1] + id[2] + id[3] + id[4] + id[5] + str(checksum % 10)    
        print("valid id is ", id)

def coupon():
    coup = input("coupon : ")
    sum = 0
    for x in range(4):
        sum += int(coup[x + 2])
    check = True
    if coup[0] >= "A" and coup[0]<"Z" and coup[1] >= "A" and coup[1]<"Z" :
        for x in range(4):
            if coup[x + 2] >= "0" and coup[x + 2] <= "9":
                check = True
        if check :
            if coup[6] == "-":
                if coup[7] == str(sum)[len(str(sum)) - 1]:
                    print("valid coupon, 4.0 GPA acheived")
                else:
                    print("invalid coup")  
            else:
                print("coup invads bru")
        else:
            print("invalid coupon")                  
    else:
        print("invalid coupon, no 4.0 sorry")                

def addtime():
    time = input("whats the time : ")
    mintoadd = int(input("how much to add : "))
    hours = int(time[:2])
    add = int(time[3:]) + mintoadd
    if add > 59:
        add -= 60
        hours += 1
        if hours == 24:
            hours = 0
    if len(str(hours)) == 1:
        newtime = "0" +  str(hours) + ":"
    else:
        newtime = str(hours) + ":"    
    if len(str(add)) == 1:
        newtime += "0" + str(add)
    else:
        newtime += str(add)
    print("new time is : ", newtime)

def duration():
    first = input("whats the time: ")
    last = input("whats the time after: ")
    sum1 = int(first[:2]) * 60 + int(first[3:])
    sum2 = int(last[:2]) * 60 + int(last[3:])
    if sum2 < sum1:
        sum2 += 24 * 60
    diff = sum2 - sum1
    hours = diff // 60
    mins = diff % 60
    print("the difference is:", hours, "hours", mins, "minutes")

def conflict():
    start1 = int(input("whats ur first meeting time : "))
    end1 = int(input("end of first meeting : "))
    start2 = int(input("start of second meeting : "))
    end2 = int(input("end of second meeting : "))
    if start1 < end2 and start2 < end1:
        print("conflict")
    else:
        print("no conflict")

def cinema():
    age = int(input("whats ur age : "))
    show = input("show time : ")
    seat = input("seat type : ")
    member = input("are u member : ") == "yes"
    check = True

    if show == "m":
        bill = 500
    elif show == "e":
        bill = 800
    else :
        check = False    
    if seat == "p":
        bill += 300
    else :
        check = False 
    if age < 12 or age > 60:
        bill *= 0.8
    else :
           check = False      
    if member:
        bill *= .9
    else :
            check = False    
    if check :
        print("ur total bill is : ", int(bill))
    else:
        print("invalid values entered")

def fare():
    base = int(input("whats the base distance (in kilometers) : "))
    waiting = int(input("how much have u been waiting : "))
    peak = input("is it peak time? ") == "yes"
    rain = input("is it raining? ") == "yes"
    fare = 120 + (base * 35) + (waiting*4)
    if peak :
        fare *= 1.25 
    if rain :
        fare *= 1.10
    print("ur final fare is : ", fare)

def billpay():
    bill = int(input("whats ur bill : "))
    check = False
    total = 0
    while not check:
        note = int(input("which note : "))
        if note == 0:
            break
        else:
            notes = int(input("how many notes of this : "))
            total += (note * notes)
    if total > bill :
        print("ur change is ", total - bill)
    elif total == bill :
        print("exact amount")
    else:
        print("money left to pay : ", bill - total)

def parkingpen():
    entry = input("enter time : ")
    exit = input("exit time : ")
    ticketlost = input("ticket lost : ") == "yes"
    hour = int(exit[:2]) - int(entry[:2])
    mindif = int(exit[3:]) - int(entry[3:])
    fee = 80*hour
    if mindif > 0:
        fee += 80
    if fee > 800:
        fee = 800
    if ticketlost :
        fee = 1500 
    print("ur total fee is : ", fee)

def mobiledata():
    monthly = int(input("how many minutes : "))
    data = int(input("how many GBs : "))
    budget = int(input("whats ur budget : "))
    if budget >= 3000:
        if monthly <= 1000 and monthly > 500 and data >15 and data <= 40: 
            print("plan C")
        elif monthly <= 500 and monthly > 200 and data > 5 and data <= 15:
            print("plan B")
        elif monthly <= 200 and data <= 5:
            print("plan A")
        else:
            print("no suitable plan")
    elif budget > 1000 and budget < 3000: 
         if monthly <= 500 and monthly > 200 and data > 5 and data <= 15:
            print("plan B")
         elif monthly <= 200 and data <= 5:
            print("plan A")
         else:
            print("no suitable plan")        
    else:
        if monthly <= 200 and data <= 5:
                    print("plan A")
        else:
                    print("no suitable plan")

def words():
    num = int(input("whats ur number : "))
    thousand = num // 1000
    h = (num // 100) % 10
    tens = (num // 10)%10
    unit = num % 10
    if len(str(num)) != 4:
        print("invalid num addes")
    else:    
        if thousand == 1:
            print("one thousand")
        elif thousand == 2:
            print("two thousand")
        elif thousand == 3:
            print("three thousand")
        else:
            print("four thousand")
        if h == 1:  
            print("one hundred")
        elif h == 2:  
            print("two hundred")
        elif h == 3:  
            print("three hundred")
        elif h == 4:  
            print("four hundred")
        elif h == 5:  
            print("five hundred")
        elif h == 6:  
            print("six hundred")
        elif h == 7:  
            print("seven hundred")
        elif h == 8:  
            print("eight hundred")  
        elif h == 9:
            print("nine hundred")
        else:
            print("",end="")
        if tens == 1:
            if unit == 0:
                print("ten")
            elif unit == 1:
                print("eleven")
            elif unit == 2:
                print("twelve")
            elif unit == 3:
                print("thirteen")
            elif unit == 4:
                print("fourteen")
            elif unit == 5:
                print("fifteen")
            elif unit == 6:
                print("sixteen")
            elif unit == 7:
                print("seventeen")
            elif unit == 8:
                print("eighteen")
            elif unit == 9:
                print("nineteen") 
        elif tens == 2:
            print("twenty") 
        elif tens == 3:
            print("thirty")
        elif tens == 4:
            print("fourty")
        elif tens == 5:
            print("fifty")
        elif tens == 6:
            print("sixty")    
        elif tens == 7:
            print("seventy")
        elif tens == 8:
            print("eighty")
        elif tens == 9:
            print("ninety")
        elif tens == 0:
            print("", end="")
        if tens != 1:
            if unit == 1:
                print("one")
            elif unit == 2:
                print("two")
            elif unit == 3:
                print("three")
            elif unit == 4:
                print("four")
            elif unit == 5:
                print("five")                
            elif unit == 6:
                print("six")
            elif unit == 7:
                print("seven")
            elif unit == 8:
                print("eight")
            elif unit == 9:
                print("nine")
            elif unit == 0:
                print("",end="")

def digenc():
    num = input("whats ur number : ")
    key = int(input("whats the key: "))
    new = ""
    for char in num : 
        sum = int(char) + key
        new += str(sum % 10)
    print("encrypted number is :",new)

def trans():
    data = input("whats ur 5 length word : ")
    if data[2] >= "A" and data[2] <= "Z":
        print(data[4] + data[3] + data[0] + data[1] + data[2])
    elif data[2] >= "a" and data[2] <= "z":
        print(data[1] + data[2] + data[3] + data[4] + data[0])
    elif data[2] >= "0" and data[2] <= "9":
        print(data[1] + data[0] + data[2] + data[4] + data[3])
    else:
        print(data[::-1])

def chesscolor():
    move = input("whats ur move : ")
    if move[0] >= "a" and move[0] <= "h":
        if move[1] > "1" and move[1] <= "8":
            if move[0] == "a" or move[0] == "c" or move[0] == "e" or move[0] == "g":
                if int(move[1]) % 2 == 0:
                    print("white")
                else:
                    print("black")
            else:
                if int(move[1]) % 2 == 0:
                    print("black") 
                else:
                    print("white")
        else:
            print("invalid")
    else:
        print("invalid")

def nexty():
    leap = False
    today = input("whats todays date : ")
    if (int(today[6:]) % 400 == 0) or (int(today[6:]) % 4 == 0 and int(today[6:]) % 100 != 0):
        if today[3:5] == "02":
            if today[:2] > "29":
                print("invalid date")
                leap = True    
    if not leap :  
        if today[3:5] == "02" :
            if today[:2] == "28":
                newday = 1
                newmonth = int(today[3:5]) + 1
                if newmonth == 13:
                    newmonth = 1
                    newyear = int(today[6:]) + 1 
            elif today[:2] > "28":
                print("invalid date")
            else :
                newday = int(today[:2]) +1
        elif (int(today[3:5]) % 2 != 0 or today[3:5] == "08") and today[3:5] <= "08":
            if today[:2] == "31":
                newday = 1
                newmonth = int(today[3:5]) + 1
            elif today[:2] > "31":
                print("invalid date")    
            else:
                newday = int(today[:2]) + 1
        else:
            if today[:2] > "30":
                print("invalid data")
            elif today[:2] == "30":
                newday = 1
                newmonth = int(today[3:5]) + 1
                if newmonth == 13:
                    newmonth = 1
            else:
                newday = int(today[:2]) + 1 
    else:
        if today[3:5] == "02":
            if today[:2] == "29":
                newday = 1
                newmonth = int(today[3:5]) + 1
            elif today[:2] > "29":    
                print("invalid date")
            else:
                newday = int(today[:2]) + 1
    if len(str(newday)) == 1 and len(str(newmonth)) == 1:
        print("0", newday, "/", "0", newmonth, "/", newyear)
    elif len(str(newday)) == 2 and len(str(newmonth)) == 1:
        print(newday, "/", "0", newmonth, "/", newyear)    
    elif len(str(newday)) == 1 and len(str(newmonth)) == 2:
        print("0", newday, "/",newmonth, "/", newyear )
    else:
        print(newday, "/", newmonth, "/",newyear) 


def next():
    leap = False
    today = input("whats todays date : ")
    newyear = int(today[6:])
    newmonth = int(today[3:5])
    newday = int(today[:2])
    if (newyear % 400 == 0) or (newyear % 4 == 0 and newyear % 100 != 0):
        leap = True
        if today[3:5] == "02":
            if today[:2] > "29":
                print("invalid date")
                return
    if not leap:
        if today[3:5] == "02":
            if today[:2] == "28":
                newday = 1
                newmonth = int(today[3:5]) + 1
            elif today[:2] > "28":
                print("invalid date")
                return
            else:
                newday = int(today[:2]) + 1
        elif (int(today[3:5]) % 2 != 0 or today[3:5] == "08") and int(today[3:5]) <= 8:
            if today[:2] == "31":
                newday = 1
                newmonth = int(today[3:5]) + 1
            elif today[:2] > "31":
                print("invalid date")
                return
            else:
                newday = int(today[:2]) + 1
        else:
            if today[:2] > "30":
                print("invalid date")
                return
            elif today[:2] == "30":
                newday = 1
                newmonth = int(today[3:5]) + 1
            else:
                newday = int(today[:2]) + 1
    else:
        if today[3:5] == "02":
            if today[:2] == "29":
                newday = 1
                newmonth = int(today[3:5]) + 1
            elif today[:2] > "29":
                print("invalid date")
                return
            else:
                newday = int(today[:2]) + 1
        elif (int(today[3:5]) % 2 != 0 or today[3:5] == "08") and int(today[3:5]) <= 8:
            if today[:2] == "31":
                newday = 1
                newmonth = int(today[3:5]) + 1
            elif today[:2] > "31":
                print("invalid date")
                return
            else:
                newday = int(today[:2]) + 1
        else:
            if today[:2] > "30":
                print("invalid date")
                return
            elif today[:2] == "30":
                newday = 1
                newmonth = int(today[3:5]) + 1
            else:
                newday = int(today[:2]) + 1
    if newmonth == 13:
        newmonth = 1
        newyear += 1
    if len(str(newday)) == 1 and len(str(newmonth)) == 1:
        print("0", newday, "/", "0", newmonth, "/", newyear)
    elif len(str(newday)) == 2 and len(str(newmonth)) == 1:
        print(newday, "/", "0", newmonth, "/", newyear)
    elif len(str(newday)) == 1 and len(str(newmonth)) == 2:
        print("0", newday, "/", newmonth, "/", newyear)
    else:
        print(newday, "/", newmonth, "/", newyear)

def sumstr():
    sum = 0
    data = input("whats ur input : ")
    for char in data:
        if char >= "0" and char <= "9":
            sum += int(char) 
    print("ur sum from the string is", sum)

def addmin():
    time = input("whats the time : ")
    nextmin = 0
    nexthour = 0
    nextday = ""
    if int(time[:2]) == 23:
        if int(time[3:]) == 59:
            nextday = "00:00"
            print("the time in the next minute is:", nextday)
            return
        else:
            nextmin = int(time[3:]) + 1
            nexthour = int(time[:2])
    elif int(time[3:]) == 59:
        nextmin = 0
        nexthour = int(time[:2]) + 1
    else:
        nextmin = int(time[3:]) + 1
        nexthour = int(time[:2])
    if len(str(nextmin)) == 1 and len(str(nexthour)) == 1:
        print("time after a minute is " + "0" + str(nexthour) + ":" + "0" + str(nextmin))
    elif len(str(nextmin)) == 2 and len(str(nexthour)) == 1:
        print("time after a minute is " + "0" + str(nexthour) + ":" + str(nextmin))
    elif len(str(nextmin)) == 1 and len(str(nexthour)) == 2:
        print("time after a minute is " + str(nexthour) + ":" + "0" + str(nextmin))
    else:
        print("time after a minute is " + str(nexthour) + ":" + str(nextmin))

def lageorder():
    x = int(input("what ur num : "))
    y = int(input("what ur num : "))
    z = int(input("what ur num : "))
    large = z
    large2 = 0
    if x > y and x > z :
        if y > z:
            large = x
            large2 = y
            large3 = z
        else:
            large = x
            large2 = z
            large3 = y    
    elif y > z and y > x:
        large = y
        if x > z :
            large2 = x
            large3 = z
        else:
            large2 = z
            large3 = x    
    else:
        large = z
        if x > y :
            large2 = x
            large3 = y
        else:
            large2 = y
            large3 = x
    print("the largest is", large)
    print("second largest is", large2)
    print("third largest is", large3)

def zoneconvert():
    time = input("whats the time: ")
    hours = int(time[:2])
    shift = int(input("what shift do u want : "))
    if shift > 0:
        hours += shift
        if hours>24:
            hours -= 24
    else:
        hours -= shift
        if hours < 0:
            hours += 24
    if len(str(hours)) == 1:
        print("new time is" + "0" + str(hours) + time[2:])
    else:
        print("new time is" + " " +  str(hours) + time[2:])

def scode():
    code = input("whats ur code : ")
    if len(code) == 10:
        if code[6] == "-":
            for x in range(6):
                if code[x] >= "0" and code[x] <= "9":
                    kharab = False
                else:
                    kharab = True
                    break
            if not kharab :
                for x in range(3):
                    if code[x+7] >= "0" and code[x+7] <= "9":
                        kharab = False
                    else:
                        kharab = True
                        break        
            if not kharab:
                print("valid code")
                year = int("20" + code[:2])
                month = int(code[2:4])
                day = int(code[4:6])
                score = int(code[7:])
                if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                    if month == 2:
                        if day > 29:
                            return ("wrong date insetrted")
                elif month == 2:
                    if day > 28:
                        return ("wrong date inserted")
                else:
                    year = year
                    month = month
                    day = day
                if score % 3 == 0:
                    print("type a")
                elif score % 5 == 0 :
                    print("type b")
                else :
                    print("type c")                        
                if score > 500:
                    print("high score :", score)
                elif score >= 250 and score <= 500:
                    print("medium score :", score)
                else:
                    print("low score :", score)  

def atm():
    balance = 10000
    countW = 0
    countD = 0
    totalW = 0
    totalD = 0
    largestD = 0
    largestW = 0
    transaction = input("whats ur withdraw and deposit : ")
    x = 0
    while x < len(transaction):
        if transaction[x] == "W":
            count = x + 1
            while count < len(transaction) and transaction[count] != "W" and transaction[count] != "D":
                count += 1
            if count == len(transaction):
                amount = int(transaction[x+1:])
            else:
                amount = int(transaction[x+1:count])
            if amount > balance:
                print("withdrawal rejected:", amount)
            else:
                balance -= amount
                totalW += amount
                countW += 1
                if amount > largestW:
                    largestW = amount
        elif transaction[x] == "D":
            count = x + 1
            while count < len(transaction) and transaction[count] != "W" and transaction[count] != "D":
                count += 1
            if count == len(transaction):
                amount = int(transaction[x+1:])
            else:
                amount = int(transaction[x+1:count])
            balance += amount
            totalD += amount
            countD += 1
            if amount > largestD:
                largestD = amount
        x += 1
    print("final balance :", balance)
    print("number of withdrawals :", countW)
    print("number of deposits :", countD)
    print("total withdrawal amount :", totalW)
    print("total deposit money :", totalD)
    print("largest withdrawal :", largestW)
    print("largest deposit :", largestD)

def grocery():
    data = input("what are the items : ")
    money = 5000
    countP = 0
    countR = 0
    largestP = 0
    totalF = 0
    totalC = 0
    totalE = 0
    x = 0
    while x < len(data):
        if data[x] == "F":
            count = x + 1
            while count < len(data)and data[count] != "F" and data[count] != "C" and data[count] != "E":
                count +=1 
            if count == len(data):
                price = int(data[x+1:])
                purchase = money - price
            else: 
                price = int(data[x+1 : count])
                purchase = money - price
            if purchase >= 0:
                    money -= price
                    countP += 1
                    totalF += price
                    if price > largestP:
                        largestP = price
            else:
                    countR +=1 
        elif data[x] == "C":
            count = x + 1
            while count < len(data) and data[count] != "F" and data[count] != "E" and data[count] != "C" :
                count +=1
            if count == len(data):
                price = int(data[x+1:])
                purchase = money - price
            else:
                price = int(data[x+1:count])
                purchase = money - price
            if purchase >= 0:
                    money -= price
                    countP += 1
                    totalC += price
                    if price > largestP:
                        largestP = price
            else:
                    countR += 1
        elif data[x] == "E":
            count = x + 1
            while count < len(data) and data[count] != "F" and data[count] != "C" and data[count] != "E":
                count +=1
            if count == len(data):
                price = int(data[x+1:])
                purchase = money - price
            else:
                price = int(data[x+1:count])
                purchase = money - price
            if purchase >= 0:
                    money -= price
                    countP += 1
                    totalE += price
                    if price > largestP:
                        largestP = price
            else:
                    countR += 1
        x += 1
    print("largest purchase :", largestP)
    print("total amount of food :", totalF)
    print("total amount of clothes :",totalC)
    print("total amonut of electronics :", totalE)
    print("rejected purchases :", countR) 
    print("accepted purchases :", countP)
    print("money remaining :", money)
    print("total spent :", totalF + totalC + totalE)

def classroom():
    data = input("whats ur input : ")
    lowest = 9999
    largest = -100
    sum = 0
    students = 0
    passcount = 0
    fail = 0
    highestu = ""
    lowestst = ""
    x = 0
    while x < len(data):
        student = ""
        count = x + 1
        while count < len(data) and data[count] != ",":
            count += 1
        if count == len(data):
            for z in range(x, count):
                student += data[z]
        else:
            for z in range(x, count):
                student += data[z]
        for y in range(len(student)):
            if student[y] == ":":
                marks = student[y+1:]
                name = student[:y]
                if int(marks) > largest:
                    largest = int(marks)
                    highestu = name
                if int(marks) < lowest:
                    lowest = int(marks)
                    lowestst = name
                if int(marks) >= 50:
                    passcount += 1
                else:
                    fail += 1
                sum += int(marks)
                students += 1
        x = count + 1
    print("lowest student :", lowestst)
    print("highest student :", highestu)
    print("number of students :", students)
    print("passed :", passcount)
    print("failed :", fail)
    print("class mean :", sum / students)
    print("highest marks :", largest)
    print("least marks :", lowest)
