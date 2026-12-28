def small(data):
    for x in range(len(data)):
        print(ord(data[x]) - ord('a'),end = " ")

def change():
    data = input("whats ur input : ")
    new = ""
    for char in data:
        if char >= 'a' and char <= 'z':
            new += chr(ord(char) - 32)
        else:
            new += chr(ord(char)+ 32)    
    return(new) 

def rotate():
    data = input("whats ur input : ") 
    key = int(input("whats the key : "))
    new = ""
    for char in data:
        if char >= 'a' and char <= 'z':
            if chr(ord(char) + key) > 'z':
                for x in range(key):
                    if chr(ord(char) + x) == 'z':      
                        new += chr(ord('a') + key - x -1)
            else:
                new += chr(ord(char) + key)            
        elif char>= 'A' and char<= 'Z':   
            if chr(ord(char) + key) > 'Z':
                for x in range(key):
                    if chr(ord(char) + x) == 'Z':      
                        new += chr(ord('A') + key - x -1)
            else:
                new += chr(ord(char) + key)            
        else:
                new += char            
    return(new)

def calc(a, operator, b):
    if a >= 0 and a <= 99999 and b >= 0 and b<= 99999:
        return("valid operands")
    else:
        return("invalid operand")
        return False    
    if operator == "+" :
        return("valid operator")
        return(a + b)
    elif operator == "-" :
        return("valid operator")
        return(a - b)
    elif operator == "*":
        return("valid operator")
        return(a * b)
    elif operator == "/" :
        return("valid operator")
        return(a / b)   
    elif operator == "//":
        return("valid operator")
        return(a//b)
    else:
        return("invalid operator")
        return False

def encodeyear(year):
    sum = 0
    for char in str(year):
        sum += int(char)
    return (year % sum)
def encodename(first, last):
    new = first[len(first)- 3:] + last[:3] + str(len(last)) + str(len(first) + 1)
    return new 
def password(year,first,last):
    passw = ""
    if encodeyear(year) % 2 != 0:
        passw = "%" + encodename(first,last) + str(len(encodename(first,last))) + "*"
    else:
        passw = str(encodeyear(year)) + str(encodeyear(year)) + "$" + encodename(first,last) + encodename(first,last) + "89"
    return(passw) 

def check(data):
    if data[:3] == data[len(data) - 3::-1]:
        return("si")
    else:
        return("no sir")

def formatname(first, last):
    ffirst = ""
    flast = ""
    for x in range(len(first)):
        if x == 0 and first[0] >= "a" and first[0] <= "z":
            ffirst += chr(ord(first[0]) - 32)
        else:
            ffirst += first[x]
    for i in range(len(last)):
        if i == 0 and last[0] >= "a" and last[0] <= "z":
            flast += chr(ord(last[0]) - 32)
        else:
            flast += last[i]
    name = ffirst + " " + flast       
    return name    

def avg(marks):
    global average
    total = 0
    for x in range(len(marks)):
        total += marks[x]
    average = total/len(marks) 
    return average

def grade(average):
    if average >= 80:
        return "A"
    return "youve failed" 

def genaratereport(first, last, marks):
    report = f"""
student = {formatname(first,last)}
average marks = {avg(marks)}
grade = {grade(average)}
"""
    return report

def stock():
    data = [7, 1, 5, 3, 6, 4]
    buy = int(input("when do u wanna buy : "))
    sell = 0
    sellprice = 0
    buyprice = data[buy - 1]
    profit = -122
    for y in range(buy,len(data)):
            if data[y] - buyprice > profit:
                sell = y -1
                sellprice = data[y]
                profit = data[y] - buyprice
    print("bougth on day", buy, "and sold on", sell)
    print("price buy :", buyprice)
    print("sold at", sellprice)
    print("profit of", profit)
stock()
