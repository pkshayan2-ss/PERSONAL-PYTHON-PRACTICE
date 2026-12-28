from random import randint, random, choice
def distance():
    item = input("whats ur input : ")
    for char in item :
        dis = ord(char) - ord("a")
        print(dis, end= " ")

def change():
    item = input("whats ur input : ")
    new = ""
    for char in item:

        if char >= "A" and char <= "Z":
            new += chr(ord(char) + 32)
        if char >= "a" and char <= "z":
            new += chr(ord(char) - 32)        
    print(new)        

def enc():
    item = input("whats ur input : ")
    k = int(input("k : "))
    new = ""
    for char in item:
        if char >= "A" and char <= "Z":
            if char == "Z":
                new += chr(ord("A")+ k - 1)
            else :
                new += chr(ord(char) + k)    
        elif char >= "a" and char <= "z":
            if char == "z":
                new += chr(ord("a") + k - 1)
            else :
                new += chr(ord(char) + k)
        else:
            new += char
    print("encrypted is :",new)                            


def passw():
    first = input("whats ur first name : ")
    last = input("whats ur last name : ")
    year = input("year of birth : ")
    yearsum= 0
    for char in year :
        yearsum += int(char)
    yearrem = int(year) % yearsum
    half = first[len(first) - 3:]
    otherhalf = last[:3]
    join = half + otherhalf + str(len(first) + 1)
    if yearrem % 2 == 0:
        print(yearrem,end="")
        print(yearrem,end="")
        print("$",end="")
        print(join,end="")
        print(join,end="")
        print("89")
    else:
        print("%" + join + str(join) + "*")



def numtrans():
    num = int(input("Enter a number: "))

    thousands = num // 1000
    hundreds = (num // 100) % 10
    tens = (num // 10) % 10
    ones = num % 10

    # Thousands
    if thousands == 1:
        print("One Thousand", end=" ")
    elif thousands == 2:
        print("Two Thousand", end=" ")
    elif thousands == 3:
        print("Three Thousand", end=" ")
    elif thousands == 4:
        print("Four Thousand", end=" ")

    # Hundreds
    if hundreds == 1:
        print("One Hundred", end=" ")
    elif hundreds == 2:
        print("Two Hundred", end=" ")
    elif hundreds == 3:
        print("Three Hundred", end=" ")
    elif hundreds == 4:
        print("Four Hundred", end=" ")
    elif hundreds == 5:
        print("Five Hundred", end=" ")
    elif hundreds == 6:
        print("Six Hundred", end=" ")
    elif hundreds == 7:
        print("Seven Hundred", end=" ")
    elif hundreds == 8:
        print("Eight Hundred", end=" ")
    elif hundreds == 9:
        print("Nine Hundred", end=" ")

    # 10 to 19
    if tens == 1:

        if ones == 0:
            print("Ten", end=" ")
        elif ones == 1:
            print("Eleven", end=" ")
        elif ones == 2:
            print("Twelve", end=" ")
        elif ones == 3:
            print("Thirteen", end=" ")
        elif ones == 4:
            print("Fourteen", end=" ")
        elif ones == 5:
            print("Fifteen", end=" ")
        elif ones == 6:
            print("Sixteen", end=" ")
        elif ones == 7:
            print("Seventeen", end=" ")
        elif ones == 8:
            print("Eighteen", end=" ")
        elif ones == 9:
            print("Nineteen", end=" ")

    # Tens
    elif tens == 2:
        print("Twenty", end=" ")
    elif tens == 3:
        print("Thirty", end=" ")
    elif tens == 4:
        print("Forty", end=" ")
    elif tens == 5:
        print("Fifty", end=" ")
    elif tens == 6:
        print("Sixty", end=" ")
    elif tens == 7:
        print("Seventy", end=" ")
    elif tens == 8:
        print("Eighty", end=" ")
    elif tens == 9:
        print("Ninety", end=" ")

    # Ones
    if tens != 1:

        if ones == 1:
            print("One", end=" ")
        elif ones == 2:
            print("Two", end=" ")
        elif ones == 3:
            print("Three", end=" ")
        elif ones == 4:
            print("Four", end=" ")
        elif ones == 5:
            print("Five", end=" ")
        elif ones == 6:
            print("Six", end=" ")
        elif ones == 7:
            print("Seven", end=" ")
        elif ones == 8:
            print("Eight", end=" ")
        elif ones == 9:
            print("Nine", end=" ")


def revcheck():
    item = input("whats ur input : ")
    rev = item[int(len(item)/2):]
    if item[:int(len(item)/2)] == rev[::-1]:
        print("check successful")
    else: 
        print("check unsuccessful")



def timetrans():
    time = input("whats the time : ")
    hours = int(time[0:2])
    min =  time[3:5]
    if time[2] != ":":
        return print("wrong time.")
    else:
        if hours == 0:
            newh = 12
        elif hours < 12 and hours != 0:
            newh = hours 
        elif hours > 12 and hours <= 24:
            newh = hours - 12
        else :
            print("wrong time inserted")
        if min > "60" or min < "00":
           return print("wrong time inserted")
    if hours > 12 and hours < 24:    
        print(newh, ":", min, "pm")
    elif hours < 12 :
        print(newh, ":", min, "am")  

def ware():
    product = input("product code : ")
    total = 0
    for char in product[:len(product) - 1]:
        total += int(char)
    checkmod = total % 26
    if chr(ord(chr(checkmod+65))) == product[4]:
        print("valid product code")
    else :
        print("invalid product code")    

def enc():
    item = input("whats ur input : ")
    if item[2] >= "A" and item[2] <= "Z":
        if item[0] >= "a" and item[0] <= "z" and item[4] >= "a" and item[4] <= "z":
            temp = item[0]
            item = chr(ord(item[4] - 32)) + item[1] + item[2] + item[3] + chr(ord(temp) -32)
        elif item[0] >= "A" and item[0] <= "A" and item[4] >= "a" and item[4] <= "z":
            temp = item[0]
            item = chr(ord(item[4]) - 32) + item[1] + item[2] + item[3] + chr(ord(temp) + 32)
        elif item[0] >= "A" and item[0] <= "Z" and item[4] >= "A" and item[4] <= "Z":
            temp = item[0]
            item = chr(ord(item[4]) + 32) + item[1] + item[2] + item[3] + chr(ord(temp) + 32)
        else :
            temp = item[0]
            item = chr(ord(item[4]) + 32) + item[1] + item[2] + item [3] + chr(ord(temp) - 32)
    elif item[2] >= "a" and item[2] <= "z":
        if item[1] >= "a" and item[1] <= "z" and item[3] >= "a" and item[3] <= "z":
            temp = item[1]
            item = item[0] + chr(ord(item[3]) -32) + item[2] + chr(ord(temp) - 32) + item[4]
        elif item[1] >= "A" and item[1] <= "Z" and item[3] >= "A" and item[3] <= "Z" :
            temp = item[1]
            item = item[0] + chr(ord(item[3]) + 32) + item[2] + chr(ord(temp) + 32)  + item[4]
        elif item[1] >= "a" and item[1] <= "z" and item[3] >= "A" and item[3] <= "Z":
            temp = item[1]
            item = item[0] + chr(ord(item[3]) + 32) + item[2] + chr(ord(temp) - 32) + item[4]
        else :
            temp = item[1]
            item = item[0] + chr(ord(item[3]) - 32) + item[2] + chr(ord(temp) +32) + item[4]         
    else :
        item = item[::-1]   
    print(item)      


def ludo():
    x = randint(1,6)
    y = randint(1,6)
    count = 2
    check = False
    while not check :
        z = randint(1,6)
        if x==y and y==z and z==6:
            check = True
        count += 1
        x = y
        y = z
    print("youve beaten the game after", count, "tries.")

def head():
    x = randint(0,1)
    y = randint(0,1)
    check = True
    flips = 2
    while check :
        z = randint(0,1)
        if z==1 and x==y and y==z:
            check = False
        flips += 1
    print("THREE CONSECUTIVE HEADS AFTER", flips, "flips.")        


def lucky():
    x = randint(1,9)
    print(x)
    attempts = 1
    check = False
    while not check:
        y = randint(1,9)
        print(y)
        if x == y:
            print("lucky number :", y)
            check = True
        x = y    
        attempts += 1
    print("attempts :", attempts)

def dice():
    x = randint(1,6)
    y = randint(1,6)
    z = randint(1,6)
    print(x)
    print(y)
    print(z)
    check = False
    count = 3
    while not check:
        a = randint(1,6)
        print(a)
        if a % 2 == 0 and x % 2 == 0 and y % 2 == 0 and z % 2 == 0 :
            check = True

        count += 1
        x = y
        y = z
        z = a
    print("youve been successful after", count , "tries.")


def prime():
    num = int(input("whats ur input : "))
    check = False
    count = 2
    if num == 1:
        check = True
        print("dont add 1")
    while count < num :
        if num % count == 0:
            check = True
        count+=1    
    if check:
        print("number is not a prime number")
    elif not check :
        print("number is a prime number")

def thrrev():
    num = int(input("whats ur number :"))
    hund = num // 100
    ten = (num //10) %10
    unit = num % 10
    print("sum is ", hund + ten + unit)
    array = [unit,ten,hund]
    for x in range(len(array)):
        print(array[x], end="")

def hunddie():
    count1 = 0
    count2 = 0
    count3 = 0
    count4 = 0
    count5 = 0
    count6 = 0
    for x in range(100):
        die = randint(1,6)
        if die == 1:
            count1 +=1
        elif die == 2:
            count2 += 1
        elif die == 3:
            count3 += 1
        elif die == 4 :
            count4 += 1
        elif die == 5:
            count5+= 1
        else :
            count6 += 1    
    print("1 :", count1)
    print("2 :",count2)
    print("3 :", count3)
    print("4 :",count4)
    print("5 :", count5)
    print("6 :",count6)


def bossludo():
    check6 = False
    countcheck = False
    highroll = 0
    lowroll = 6
    c6 = 0
    count = 2
    even = 0
    odd = 0
    x = randint(1,6)
    y = randint(1,6)
    total = 0
    array = [x,y]
    while not countcheck and not check6:
        z = randint(1,6)
        array.append(z)
        if x == y and y ==z and z== 6:
            check6 = True
        count += 1    
        if count == 50:             #50 
            countcheck = True
        if x > highroll:
            highroll = x
        elif y > highroll:
            highroll = y
        else:
            highroll = z
        if x < lowroll:
            lowroll = x
        elif y < lowroll:
            lowroll = y
        else :
            lowroll = z     
        print(array)
        x = y
        y = z       
    for x in range(len(array)):
        total += array[x]
        if array[x] == 6:
            c6 += 1
        if array[x] % 2 == 0:
            even +=1    
        else :
            odd +=1 
    if check6 == False:
        print("cons 6s didnt occur")
    else:
        print("cons 6s did occur")
    print("number of odds :", odd) 
    print("number of even :", even)
    print("average :", total/len(array))
    print("number of rollls :", count)
    print("highest roll :", highroll)
    print("lowest roll :",lowroll)   
    print("number of 6s :", c6)


 #players = [["player1", "player2", "player3", "player4", "player5", "player6", "player7", "player8"],
            # [str(randint(1,100)),str(randint(1,100)),str(randint(1,100)),str(randint(1,100)),str(randint(1,100)),str(randint(1,100)),str(randint(1,100)),str(randint(1,100))]]

 # for x in range(0,8):
   # print(players[0][x], end=" ")
    #print("has strength", players[1][x])


def playermatch():
    global players
    player1 = randint(1,8)
    opp = randint(1,8)
    if player1 == opp :
        opp = randint(1,10)
    matchplayer1 = players[0][player1 - 1]
    player1str = players[1][player1 -1]
    matchplayer2 = players [0][opp - 1]
    player2str = players[1][opp - 1]
    print("match up of", matchplayer1,"against", matchplayer2 )
    print(matchplayer1, "has strength of", player1str, "and", matchplayer2,"has strength of", player2str)

    if int(player1str) - int(player2str) > 10:
        print("winner of this one sided affair is", matchplayer1)
    elif int(player2str) - int(player1str) > 10 :
        print("winnner of this sided affair is", matchplayer2)    
    else:
        rand = randint(1,2)
        if rand == 1:
            print("what a great game between the two")
            print("the winner is", matchplayer1)
        else:
            print("what a great match between the two")
            print("and the winner of this upset is", matchplayer2)        


def RPS():
    rounds = int(input("how many rounds : "))
    game = ["rock", "paper", "scissors"]
    mywin = 0
    compwin = 0
    while mywin < (rounds//2)+1 and compwin < (rounds//2)+1:
        compchoice = choice(game)
        me = input("whats ur pick : ")
        print("computer picks :", compchoice)
        if compchoice == "rock" and me == "paper":
            mywin += 1
            print("you win")
        elif compchoice == "rock" and me == "scissors":
            print("you lose")
            compwin += 1
        elif compchoice == "scissors" and me == "paper":
            print("computer wins")
            compwin += 1
        elif compchoice   == "scissors" and me == "rock":
            print("you win")
            mywin += 1
        elif compchoice == "paper" and me == "rock":
            print("computer wins")
            compwin += 1 
        elif compchoice == "paper" and me == "scissors":
            print("you win")
            mywin += 1
        else :
            print("draw")
    if mywin == (rounds//2 + 1):
        print("you win the game")
    else :
        print("you lose. computer wins")

def shopping():
    global itemlist, itemprice
    flag = True
    itemlist = []
    total = 0
    itemprice = []
    while flag :
        item = input("whats the item : ")
        if item == "0":
            flag = False
            print("cart is empty")
        else :
            itemlist.append(item)
            price = int(input("whats the price of ur item : "))
            if price <= 0:
                price = input("whats the price of ur item : ")
                itemprice.append(price)
            else:
                itemprice.append(price)    
    for x in range(len(itemprice)):
        print(itemlist[x], end=" ")
        print("has price", itemprice[x])            
    for x in range(len(itemprice)):
        total += itemprice[x]
    aftertaxamount = total * 0.92
    print("ur total bill is", aftertaxamount)


def tictactoe():
    board =   [["-", "-", "-"],
               ["-", "-", "-"],
               ["-", "-", "-"]]
    flag = True
    bari = randint(1,2)
    while flag :
        if bari == 1:
            merow = int(input("which row : "))
            mecol = int(input("which col : "))
            board[merow][mecol] = "X"
            comprow = int(input("which row : "))
            compcol = int(input("which col : "))
            check = False
            while not check:
                if (compcol == mecol and comprow == merow) and board[comprow][compcol] != "":
                    comprow = int(input("which row : "))
                    compcol = int(input("which col : "))
                else:
                    board[comprow][compcol] = "O"
                    check = True
            print(board)        
        else:
            comprow = int(input("which row : "))
            compcol = int(input("which col : "))      
            check1 = False
            while not check1:
                if (compcol == mecol and comprow == merow) and board[comprow][compcol] != "":
                    comprow = int(input("which row : "))
                    compcol = int(input("which col : "))
                else:
                    board[comprow][compcol] = "O"
                    check1 = True
            merow = int(input("which row : "))
            mecol = int(input("which col : "))
            board[merow][mecol] = "X"  
            print(board)          

def secondconv():
    seconds = int(input("WHATS THE TIME IN SECONDS : "))
    hours = seconds // 3600
    minutes = (seconds - (hours * 3600))//60
    second = seconds - (hours * 3600) - (60 * minutes)
    print(hours)
    print(minutes)
    print(second)

def currencynotes():
    change = int(input("how much : "))
    ch500 = change//500
    ch100= (change - ch500*500)// 100
    ch50 = (change - ch500*500 - ch100*100) //50
    ch10 = (change - ch500*500 - ch100*100 - ch50*50) // 10
    print(ch500)
    print(ch100)
    print(ch50)
    print(ch10)


def dateval():
    month = int(input("whats the month : "))
    year = int(input("whats the year : "))
    if month > 0 and month < 13:
        if month == 2:
            if year % 400 == 0 or (year % 4 == 0 and year %100 != 0):
                print("29 days")
            else:
                print("28 days")    
        if month % 2 == 0 and month != 2 and month <= 6: 
            print("30 days")
        elif month % 2 != 0 and month <= 7:
            print("31 days")
        elif month % 2 == 0 and month > 6:
            print("31 days")
        elif month % 2 != 0 and month > 7:
            print("30 days")   
    else:
        print("invalid date")     

def shipping():
    orderval = int(input("order value : "))
    membership = True
    packageweigth = float(input("whats the weigth : "))
    if membership and orderval >= 3000:
        print("shipping is free")
    else :
        if packageweigth <= 2:
            print("shipping is", 200)
        elif packageweigth > 2 and packageweigth<= 5:
            print("shippning is", 350)
        elif packageweigth > 5:
            print("shipping is", 600)

def mobil():
    minutes = int(input("how many mins on the call : "))
    if minutes <= 100:
        bill = 2*minutes
    elif minutes > 100 and minutes <= 300:
        bill = (200) + ((minutes-100)*1.5)
    else :
        bill = 200 + (200 * 1.5) + (minutes - 300)
    print("ur mobile bill is", int(bill)) 

def parking():
    parked = int(input("how many hours in the parking lot : "))
    if parked == 0 or parked <0:
        print("invalid number of hours")
    else:    
        if parked == 1:
            ticket = 100
        elif parked <= 5:
            ticket = 100 + (parked - 1)*60
        elif parked > 5:
            ticket = 100 + 240 + (parked -5)*40
        print("ur ticket is :", ticket)

parking()
