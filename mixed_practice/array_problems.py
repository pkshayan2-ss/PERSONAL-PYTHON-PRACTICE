def compression(data):
    new = []
    for x in range(len(data)):
        if data[x] not in new:
            new.append(data[x])
    print("compressed array : ")
    print(new) 

def profit(stocks):
    buydate = int(input("what day do u wanna but : "))
    buyprice = stocks[buydate-1]
    largestprofit = 0
    selldate = 0
    for x in range(buydate,len(stocks)):
        if stocks[x] - buyprice > largestprofit:
            largestprofit = stocks[x] - buyprice
            selldate = x 
    if largestprofit == 0 :
        print("all days get u a lose, sorry")
    else:            
        print("the largest profit can be obtained by selling on day :", selldate)
        print("max profit is :", largestprofit)

def twoday(data):
    largesttwoday = 0
    count = 0
    x = 1
    y = 0
    trade1 = 0
    trade2 = 0
    for i in range(len(data)):
        count = 0
        x = count + 1
        trade1 = 0
        trade2 = 0
        while count < i:
            if data[i] - data[count] > trade1:
                trade1 = data[i] - data[count]
            count += 1
        x = i + 1
        y = x + 1
        while x < len(data) - 1:
            if data[y] - data[x] > trade2:
                trade2 = data[y] - data[x]
            y += 1
            if y >= len(data):
                x += 1
                y = x + 1
        if trade1 + trade2 > largesttwoday:
            largesttwoday = trade1 + trade2
    print("the largest two day profit is :", largesttwoday)

def nightmare(data):
    count0 = 0
    count1 = 0
    largestseq = 0
    for x in range(1,len(data) + 1):
        count0 = 0
        count1 = 0
        for num in data[:x]:
            if num == 0:
                count0 += 1
            else:
                count1 += 1
        if  count0 == count1 :
            if count1 + count0 > largestseq:
                largestseq = count1 + count0                        
    print(data[:largestseq])

def maxprofit(data):
    if len(data) == 0:
        print ("(0, none, none)")
    else:
        largestprofit = data[0]
        profit = 0
        start = 0
        end = 0
        for num in data:
            if num > largestprofit:
                largestprofit = num
                start = data.index(num)
                end = data.index(num)
        for x in range(len(data)):
            profit = data[x]
            for y in range(x+1, len(data)):
                profit += data[y]
                if profit > largestprofit:
                    largestprofit = profit
                    start = x
                    end = y
        print("(", largestprofit, ",", start, ",", end ,")")

def cyber(data):
    largestseq = 2
    highest = -1000
    smallest = 10000
    total = 0
    start = 0
    end = 0
    for x in range(len(data)):
        for y in range(x + 3,len(data) + 1):
            highest = -1000
            smallest = 1000
            total = 0
            if len(data[x:y]) > largestseq :
                for i in range(x,y):
                    if data[i] > highest:
                        highest = data[i]
                    if data[i] < smallest:
                        smallest = data[i]
                    total += data[i]    
                if highest - smallest <= 20:  
                    if total/len(data[x:y]) >= 60:
                        largestseq = len(data[x:y])
                        start = x
                        end = y
    print(data[start :end])

def banksecurity(data):
    flag = []
    index = 0
    for x in range(len(data)):
        if data[x] >= 0:
            index = 0
        if data[x] < 0:
            index += 1
            if abs(data[x]) > 5000:
                if x not in flag:
                    flag.append(x)
            if index >= 3:
                if x not in flag:
                    flag.append(x)
            if x == 0:
                continue
            else:
                if data[x-1] > 0:
                    if abs(data[x]) > (2 * data[x-1]):
                        if x not in flag:
                            flag.append(x)
    print(flag)

def cap():
    labs = ["Prog Studio", "SA Lab", "IST Lab 1", "IST Lab 2"]
    capacity = [102, 56, 79, 69]    
    for x in range(len(labs)):
        print("lab", labs[x], "has capacity", capacity[x])

def reverse(word):     
    result = ""
    for x in range(len(word) - 1, -1,-1):
        result = result + word[x]
    print(result)

def has_repeat(word):
    for i in range(len(word)):
        for j in range(len(word)):
            if i == j :
                continue
            else:
                if word[i] == word[j]:
                    return True
                else:
                    continue    
    return False
