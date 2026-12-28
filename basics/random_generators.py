from string import *
from random import *

#userif generators
def randomuser():
    length = int(input("how many characters : "))
    dure = int(input("how many users : "))
    characters = ascii_letters + digits
    for i in range(dure):
        user = ""
        for x in range (length):
            user += choice(characters)  
        print(user)    
            
    
#color generators
def rgbgen():
    color1 = "" 
    color2 = ""
    color3 = ""
    flag = False
    while flag == False:
        gen = str(randint(0,255))
        if len(gen) == 3:
            color1 = gen
            flag = True
    flag = False
    while flag == False:
        gen = str(randint(0,255))
        if len(gen) == 3:
            color2 = gen
            flag = True    
    flag = False
        
    while flag == False:
        gen = str(randint(0,255))
        if len(gen) == 3:
            color3 = gen
            flag = True

    print("rgb" + " " + "(" + color1 + "," + color2 + "," + color3 + ")")

rgbgen()

# REAL color generator
def colors():
    color1 = randint(0,255)
    color2 = randint(0,255)
    color3 = randint(0,255)
    print(color1,color2,color3)

colors()    

#generate HEXA
def randomhexa():
    array = []
    hex = "abcdef" + "0123456789"
    times = int(input("how many colors u want : "))
    for x in range (times):
         new = ""
         for i in range (6):
             new += choice(hex)
         array.append("#" + new)  
    print(array)              


#however many rgb colors
def inficolors():
    array = []
    times = int(input("how many colors : "))
    for c in range (times):
        r = randint(0,255)
        g = randint(0,255)
        b = randint(0,255)
        array.append((r,g,b)) 
    print(array)        

#however many hexa or rgb
def infi():
    what = input("what do u want : ")
    if what == "rgb":
        times = int(input("how many times : "))
        for x in range (times):
            colors()
    else :
        times = int(input("how many times : "))
        for i in range (times):
            randomhexa()       

#shuffle list
def shuffled(array):
    shuffle(array)
    print(array)      
shuffled([1,23,4,5,6])

#7 unique numbers    
def unique():
    num = "123456789"
    array = []
    while len(array) < 7:
        newnum = choice(num)
        if newnum not in array:
            array.append (newnum)
    print(array)            
unique()
#7 unique w module

def numsvem():
    num = "0123456789"
    print(sample (num, 7))


#RPS + recursion
def RPS():
    R = 1
    P = 2
    S = 3
    choose = [1,2,3]
    value = int(input("rock paper or scissors : "))
    if value not in [1,2,3]:
        print("please enter 1,2 or 3")
        return RPS()
    comp = int(choice (choose))   
    print(comp)
    if value == comp:
        print("draw")
    elif value == 1 and comp == 3:
        print("you win.")  
    elif value == 2 and comp == 1:
        print("you win.")
    elif value == 3 and comp == 2:
        print("you win.")
    elif value == 3 and comp == 1:
        print("i win.")
    elif value == 1 and comp == 2:
        print("i win.")         
    elif value == 2 and comp == 3:
        print("i win.")                                  
RPS()
