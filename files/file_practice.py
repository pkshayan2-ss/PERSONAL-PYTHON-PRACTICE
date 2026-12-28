total = 0
ecount = 0
ocount = 0
largest = 0
array = [12,7,20,5,16,9]
file = open("intro.txt","w")
file.write("my name is shayan\n")
file.write("i am learning python\n")
file.close()
file = open("intro.txt","r")
for line in file:
    print(line.strip())
file.close()
file = open("intro.txt", "a")
file.write("I want to become a good programmer.\n")    
file.close()
file = open("num.txt","w")
for i in array:
    file.write(str(i) + "\n")
file.close()
file = open("num.txt","r")    
for line in file:
    if int(line.strip()) % 2 == 0:
        ecount += 1
    else:
        ocount += 1    
    number = line.strip()
    total += int(number)
    if int(number) > int(largest) :
        largest = number
print(total)     
print("even : ", ecount)
print("odd : ", ocount)
print("largest : ", largest)
file.close()
file = open("num.txt", "r")
data = []
for line in file:
    data.append(line.strip())
for x in range(len(data)-1,-1,-1):
    print(data[x])
file.close()    

file = open("story.txt", "w")
file.write("shayan was great once\n")
file.write("then he fell. He needs to get back up")
file.close()
def countwords(filename):
    data = []
    file = open(filename, "r")
    for line in file:
        data.append(line)
    print(data)    
    count = len(data)
    for x in range(len(data)):
        for char in data[x]:
            if char == " ":
                count += 1
    print(count)

def search(filename, word):
    count = 0
    file = open(filename,"r")
    data = []
    for line in file:
        data.append(line)
    for x in range(len(data)):    
        words = data[x].split()
        for char in words:
            if char.lower() == word.lower():
                count += 1  
    print(count)
    file.close()
search("story.txt", "he")                
file = open("num.txt", "r")
file2 = open("even.txt", "w")
for line in file:
    if int(line) % 2 == 0:
        file2.write(line)
file.close()
file2.close()        

file = open("marks.txt", "w")
data =["Ali,78","Sara,92","Ahmed,45","Hina,85","Zain,39"]
for string in data:
    file.write(string + "\n")
file.close()    

def analyzemarks(filename):
    file = open(filename, "r")
    data = []
    highest = 0
    highach = ""
    total = 0
    failstudents = []
    for line in file :
        data.append(line)
    for x in range(len(data)):
        student = data[x]
        count = 0
        for char in student:
            if char == ",":
                print(student[count +1:])
                total += int(student[count + 1:])
                if int(student[count +1:])>int(highest):
                    highest = student[count+1:]
                    highach = student
                if int(student[count+1:]) < 50:  
                       failstudents.append(student)     
            count += 1
    print("highest acheiver :", highach, "with score of :",highest)
    print("average :", total/len(data))
    print("failed students :", failstudents)
