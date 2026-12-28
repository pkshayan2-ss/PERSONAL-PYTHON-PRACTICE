def secondlargest():
    data = [1,1,1,1,0]
    largest = data[0]
    seclargest = largest - 1
    for x in range(1,len(data)):
        if data[x] > largest :
            seclargest = largest 
            largest = data[x]
        elif data[x] > seclargest:
            seclargest = data[x]
    if largest == seclargest:
            print("list has the same elements.")
    else:
        print("the second largest element in the list is :", seclargest)

def rotate(moves):
    data = [1,2,3,4,5,6,7,8,9]
    for x in range(moves):
         temp = data[len(data) - 1]
         for y in range(len(data) - 1,0,-1):
              data[y] = data[y - 1]
         data[0] = temp 
    print(data)

def removedup():
    data = [1,2,1,2,3,4,4,5,5]
    unique = []
    for x in range(len(data)):
        if data[x] not in unique:
             unique.append(data[x])
    print(unique)

def bubblesort():
    data = [1,2,3,4,332,1,42,32,32]
    for x in range(len(data)):
         for y in range(len(data) - 1):
              if data[y] > data[y + 1]:
                   temp = data[y]
                   data[y] = data[y +1]
                   data[y+1] = temp
    print(data)

def selectionsort():
    data = [3,9,1,7]
    largest = 0
    for count in range(len(data)):
        largest = 0
        largestindex = 0
        for y in range(count,len(data)):
            if data[y] > largest:
                largest = data[y]
                largestindex = y
        temp = data[count]
        data[count] = largest
        data[largestindex] = temp
    print(data)

def merge():
    data = [1,2,3,4,5,6,7,8,9,12,15,18]
    data2 = [10,11,13,14]
    new = []
    temp = 0
    for x in range(len(data2)):
        count = 0
        while data2[x] > data[count]:
            if count == len(data) - 1:
                temp = data2[len(data2) -1]
                break
            elif data2[x] > data[count] and data2[x] < data[count +1]:
                if data[count] not in new:
                    new.append(data[count])
                new.append(data2[x])
                break
            else:
                if data[count] not in new:
                    new.append(data[count])
                count += 1
    new[len(new)-1] = data2[len(data2) - 1]
    print(new)

def longestrun():
    data = [1,2,2,2,3,3]
    equal = 0
    largest = 0
    start = 0
    for x in range(len(data)):
        equal = 0
        for y in range(x,len(data)):
            if data[x] == data[y]:
                equal += 1
        if equal > largest:
            largest = equal 
            start = x
    print("(", start,",", largest,")")

def largestsum():
    data = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    largest = 0
    sum = 0
    for x in range(len(data)):
        sum = data[x]
        for y in range(x,len(data)):
            sum += data[y]
            if sum > largest:
                largest = sum
                start = x
                end = y
            else:
                break
    print("largest sum is :", largest)
    print(data[start:end-1])

def targetsum(target):
    data = [1, 3, 4, 6, 8, 11]
    flag = False
    for x in range(len(data) -1):
        if data[x] + data[x + 1] == target:
            print("targest found")
            print("(", data[x], ",", data[x+ 1],")")
            flag = True
    if flag :
        flag = flag
    else:
        print("target not in the array")

def leader():
    data = [1,2,21,3,4,5,6]
    flag = False
    temp = 0
    found = False                      
    for x in range(len(data)):
        flag = True                    
        for y in range(x + 1,len(data)):
            if data[x] > data[y]:
                flag = True
                temp = x
            else:
                flag = False
                break
        if flag:                        
            print("leader is :", data[x])   
            found = True
    if not found:                       
        print("no leader in the house.")

def movezeros():
    data = [1,0,2,0,3,0,4,0,5,0]
    count = 0
    zero = []
    for x in range(len(data)):
        if data[x] == 0:
            zero.append(x)
            count += 1
    for y in range(len(zero)):
        data.pop(zero[y] - y)
    for z in range(count):
        data.append(0)            
    print(data)

def counting():
    data = [1,2,4,5,6,8,9]
    n = 1
    for num in data:
        if num == n:
            n += 1
            continue
        else: 
            print(len(data))
            n += 2

# 2D ARRAYS
def saddle():
    data = [[1,2],[3,0]] 
    smallestrow = 1000000 
    col = 0
    snake = 0 
    for x in range(len(data)):
        smallestrow = 100000
        col = 0
        flag = True
        for y in range(len(data[0])):
            if data[x][y] < smallestrow:
                smallestrow = data[x][y]
                col = y
        for i in range(len(data)):
            if data[i][col] > smallestrow:
                flag = False
                break
            else:
                continue
        if flag :
            print(smallestrow)
        else:
            x = x
    if not flag:
        print("no saddle in the array")       

def matrixmultiply():
    data = [[1,2],[3,4]]
    array = [[5,6],[7,8]]
    product = []
    if len(data[0]) != len(array):
        print("multiplication isnt possible")
    else:
        for x in range(len(data)):                 
            snake = []
            for y in range(len(data[0])):         
                total = 0                          
                for k in range(len(array)):        # ADDED: walk along snake x / down column y
                    total += data[x][k] * array[k][y]
                snake.append(total)
            product.append(snake)
    print(product)

def rotate():
    data = [[1,2,3,4,5],
            [6,7,8,9,10],
            [11,12,13,14,15],
            [16,17,18,19,20],
            [21,22,23,24,25]]
    for i in range(len(data)):
        for j in range(i + 1, len(data)):      
            temp = data[i][j]
            data[i][j] = data[j][i]
            data[j][i] = temp
    for x in range(len(data)):
        snake = []
        for y in range(len(data[0]) - 1,-1,-1):
            snake.append(data[x][y])
        data[x] = snake 
    for p in range(len(data)):
     print(data[p])  

def spiral(data):
    result = []
    top = 0
    bottom = len(data) - 1
    left = 0
    right = len(data[0]) - 1
    while top <= bottom and left <= right:
        # 1. top snake, left → right
        for i in range(left, right + 1):
            result.append(data[top][i])
        top += 1
        # 2. right comn, top → bottom
        for i in range(top, bottom + 1):
            result.append(data[i][right])
        right -= 1
        # 3. bottom snake, right → left (only if a snake is left)
        if top <= bottom:
            for i in range(right, left - 1, -1):
                result.append(data[bottom][i])
            bottom -= 1
        # 4. left column, bottom → top (only if a column is left)
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(data[i][left])
            left += 1
    print (result)

def magic():
    data = [[2,7,6],
            [9,5,1],
            [4,3,8]]   
    sum = 0
    prev = 0
    flag = True
    count = 0
    for x in range(len(data)):
        prev = sum
        sum = 0
        for y in range(len(data[0])):
            sum += data[x][y]
        if x == 0:
            prev = sum
        else:
            if sum == prev:
                flag = True
                continue
            else:
                flag = False
                break
    if flag: 
        for i in range(len(data)):
            prev = sum
            sum = 0
            for j in range(len(data[0])):
                sum += data[j][i]
            if sum == prev:
                flag = True
                continue
            else:
                flag = False
                break
    if flag:
        while count < len(data):
            sum += data[count][count]
            count += 1 
        if sum == prev: 
            flag = True          
            newcount = 0
            for x in range(count - 1,-1,-1):
                sum += data[newcount][x]
                newcount += 1
            if sum == prev:
                flag = True
            else:
                flag = False
        else:
            flag = False
    if flag:
        print(sum)
    else:
        print("no same sum appears")

def largestrowsum():
    data = [[-1,-2],[-3,0]]
    rowsum = 0
    largest = 0
    snake = 0
    for x in range(len(data)):
        rowsum = 0
        for y in range(len(data[0])):
            rowsum += data[x][y]
        if rowsum > largest:
            largest = rowsum
            snake = x 
    print("the snake with the largest sum is", data[snake], "with a sum of", largest)

def bordersum():
    data = [[4]]                                     
    new = []
    sum = 0
    for x in range(len(data[0])):
        if data[0][x] not in new:
            new.append(data[0][x])
    for y in range(len(data)):
        if data[y][len(data[0])-1] not in new:
            new.append(data[y][len(data[0]) -1])        
    for i in range(len(data[0])):
        if data[len(data) -1][i] not in new:
            new.append(data[len(data) -1][i])
    for k in range(len(data)):
        if data[k][0] not in new:
            new.append(data[k][0])
    for num in new:
        sum += num
    print("border sum is", sum)

def snakeorder():
    data = [[1,2,3],[4,5,6],[7,8,9]] 
    snake = []
    for x in range(len(data)):
        if x % 2 == 0 or x == 0:
            for y in range(len(data[0])):
                snake.append(data[x][y])
        else:
            for y in range(len(data[0]) -1, -1,-1):
                snake.append(data[x][y])
    print(snake) 

def traingularcheck():
    data = [[1,2,3],
            [0,4,5],
            [0,0,6]]
    upper = False
    lower = False
    checkarray = []
    for x in range(len(data)):
        for y in range(len(data[0])):
            if y == x:
                continue
            else:
                if x > y:
                    if data[x][y] == 0:
                        lower = True
                    else:
                        lower = False
                        break    
        for i in range(len(data)):
                for k in range(len(data[0])):
                    if i == k:
                        continue
                    else:
                        if i < k:
                            if data[i][k] == 0:
                                upper = True
                            else:
                                upper = False
                                break 
    if upper and lower:
        checkarray.append("TRUE")  
        checkarray.append("TRUE")
    if upper and not lower:
        checkarray.append("TRUE")
        checkarray.append("FALSE")
    if not upper and not lower:
        checkarray.append("FALSE")
        checkarray.append("FALSE")
    if not upper and lower:
        checkarray.append("FALSE")
        checkarray.append("TRUE")
    print(checkarray)    

def setzeros():
    data = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
    rowzero = []
    colzero = []
    for x in range(len(data)):
        for y in range(len(data[0])):
            if data[x][y] == 0:
                rowzero.append(x)
                colzero.append(y)
    for num in rowzero:
        for i in range(len(data[0])):
            data[num][i] = 0
    for col in colzero:
        for k in range(len(data)):
            data[k][col] = 0
    for l in range(len(data)):
        print(data[l])

def peaks():
    data = [[1,4,3],
            [6,2,5],
            [2,8,1]]  
    peak = []
    for x in range(len(data)):
        for y in range(len(data[0])):
            if x == 0:
                if y == 0 :
                    if data[x][y] > data[x+1][y] and data[x][y] > data[x][y + 1]:
                        peak.append("(",x,",",y,")")
                elif y == 1 :
                    if data[x][y] > data[x+1][y] and data[x][y] > data[x][y + 1]:
                        peak.append("(",x,",",y,")") #done with a dozen if statements 
    return True

def search(target):
    data = [[ 1,4, 7,11],
            [ 2, 5, 8,12],
            [ 3, 6, 9,16],
            [10,13,14,17]]
    position = []
    x = 0
    y = len(data[0]) -1
    while x < len(data) and y > -1:
        if target == data[x][y]:
            position = [x,y]
            break
        if target > data[x][y]:
            x += 1
        else:
            y -=1 
    if position == []:
        print("target isnt in array")
    else:            
        print("position of target is", position)

def highestrow():
    data = [[1, 2, 3], 
            [4, 5, 6],
            [7, 8, 9],
            [7, 8, 9],
            [4, 5, 6],
            [1, 2, 3]]
    sum = 0
    largest = 0
    sumstore = []
    sortedlist = []
    temp = 0
    for x in range(len(data)):
        sum = 0
        for y in range(len(data[0])):
            sum += data[x][y]
        sumstore.append(sum)
    while len(sumstore) > 0:   
        largest = 0 
        for k in range(len(sumstore)):
            if sumstore[k] > largest:
                largest = sumstore[k]
                temp = k
        sumstore.pop(temp)
        sortedlist.append(data[temp])
    for o in range(len(sortedlist)):
        print(sortedlist[o])
  

    
# FILES

def extarct():
    file = open("nums.txt","w")
    file.write("4\n10\n7\n3\n")
    file.close()

    file = open("students.txt", "w")
    file.write("Ali,85\nSara,92\nOmar,78\nHina,60\n")
    file.close()
    n = 0
    sum = 0
    largest = 0
    avg = 0
    sum2 = 0
    count = 0
    name = input("whats the name of the student : ")
    file = open("nums.txt", "r")
    for line in file:
            if int(line) > largest :
                largest = int(line)
            sum += int(line)
            n += 1
            print(line)
    file.close()
    print("number of lines are",n)
    print("the sum of all num in the file is", sum)
    print("the largest num in the file is", largest)
    file = open("students.txt", "r")
    for line in file:
        for x in range(len(line)):            
            if line[x] == ",":
                sum2 += int(line[x+1:])
                count += 1
                if line[:x] == name:
                    print(line[x + 1:])
            sum2 += int(line[x+1:])
            count += 1
    avg = sum2/count
    print("the average of the class is", avg)
    file.close()                

def average():
    file = open("students.txt", "r")
    sum = 0
    count = 0
    for line in file:
        for x in range(len(line)):
            if line[x] == ",":
                sum += int(line[x+1:])
        count += 1
    avg = sum/count
    print("the average of all the students in the file is", avg)
    file.close()

def writenum(target):
    file = open("nums.txt", "w")
    n = 1
    while n <= target:
        file.write(str(n) + "\n")
        n += 1
    file.close()
    file = open("nums.txt", "r")
    for line in file:
        print(line) 
    file.close()

def writelist():
    data = ["a","b","c"]
    file = open("students.txt", "w")
    for item in data:
        file.write(item + "\n")
    file.close()

def addstudent(name, marks):
    file = open("students.txt", "a")
    string = name + "," + marks
    file.write(string + "\n")
    file.close()


def copyfiel():
    file = open("nums.txt","r")
    file2 = open("students.txt", "a")
    for line in file:
        file2.write(str(int(line) * 2) + "\n")
    file.close()
    file2.close()

def passed():
    file = open("students.txt", "r")
    file2 = open("nums.txt","w")
    for line in file:
        for x in range(len(line)):
            if line[x] == ",":
                if int(line[x+1:]) > 70:
                    file2.write(line[:x] + "\n")
    file.close()
    file2.close()

def list():
    file = open("students.txt", "r")
    data = []
    for line in file:
        data.append(line.strip())
    file.close()
    print(data)

def counter():
    file = open("nums.txt","r")
    count = 0
    for line in file:
        count += 1
    if count == 0:
        print("file not found")
    else:
        print(count)

def dictionary():
    largest = 0
    shayanpets = ["cats", "cats", "dogs", "elephant", "lion", "parrot", "parrot", "parrot"]
    d = {}
    for animal in shayanpets:
            if animal in d:
              d[animal] += 1
            else:
                d[animal] = 1
    for k in d:
        if largest == 0 or d[k] > d[largest]:
            largest = k
    print("most appeared pet of shayan is ",largest)        
    print(d)

def filedictionary():
    file = open("students.txt","r")
    marks= {}
    for line in file:
        line = line.strip()
        for x in range(len(line)):
            if line[x] == ",":
                marks[line[:x]] = line[x+1:]
    for std in marks:           
        print(std,"has", marks[std],"marks")
    file.close()

def lettercount():
    counter = {}
    data = "mississippi"
    for x in range(len(data)):
        if data[x] in counter:
            counter[data[x]] += 1
        else:
            counter[data[x]] = 1
    print(counter)

def searchdic():
    marks = {"Ali": 85, "Sara": 92, "Omar": 78}
    for i in marks:
        if marks[i] > 80:
            print(i)

def swap():
    d = {"a": 1, "b": 2}
    swapped = {}
    for key in d:
        swapped[d[key]] = key
    print(swapped) 

def mostcommon():
    file = open("dictionary.txt","w")
    entry = input("enter sm in the file : ")             # CHANGED: ask before the loop
    while entry and entry != "no":
        file.write(entry + "\n")                          # CHANGED: add newline
        entry = input("enter sm in the file : ")          # CHANGED: ask at the end
    file.close()
    counter = {}
    largest = None                                        # CHANGED: None = nothing yet
    secondlargest = None
    thirdlargest = None
    file = open("dictionary.txt", "r")
    for line in file:
        line = line.strip()                               # CHANGED: remove \n
        if line in counter:
            counter[line] += 1
        else:
            counter[line] = 1
    file.close()                                          # CHANGED: close after reading
    for key in counter:
        if largest is None or counter[key] > counter[largest]:
            thirdlargest = secondlargest
            secondlargest = largest
            largest = key
        elif secondlargest is None or counter[key] > counter[secondlargest]:
            thirdlargest = secondlargest
            secondlargest = key
        elif thirdlargest is None or counter[key] > counter[thirdlargest]:
            thirdlargest = key
    print("the most common word is", largest)
    print("the 2nd most common word is", secondlargest)
    print("the third most common word is", thirdlargest)

def quiz12():
    quiz1 = {"Ali": 85, "Sara": 92, "Omar": 78}
    quiz2 = {"Ali": 90, "Sara": 88, "Omar": 70}
    total = {}
    for key in quiz1:
        total[key] = quiz1[key] + quiz2[key]
    print(total)

sum = 0 
y = -1
def rowsum(row,j):
    global y, sum
    if y == len(row[j]) -1:
        return row[j][y]
    y += 1
    sum = row[j][y] + rowsum(row,j)
    return sum
row = [[1,2,3],
       [4,5,6],
       [7,8,9]]
j = 1
    


def remove():
    data = [4, 2, 4, 4, 7, 2, 9]
    x = 0
    i = 0
    while x < len(data):
        i = x + 1
        while i < len(data):
            if data[x] == data[i]:
                data.pop(i)
                i -=1 
            i += 1
        x+=1   
    print(data)     
    print(len(data))

def countneg(m,i,j):
    if i == len(m)-1 and j == len(m[0]):
        return 0
    if j == len(m[0]):
        return countneg(m,i+1,0)
    if m[i][j] < 0:
        return 1 + countneg(m,i,j + 1)
    return countneg(m,i,j + 1)
print(countneg([[1, -2, 3], [-4, -5, 6]], 0, 0))

def binary(n):
    if n == 0:
        return "0"
    return binary(n//2) + str(n%2)





def subestsum(i, target):
    flag = True
    data = [3, 34, 4, 12, 5, 2]
    for x in range(len(data)):
        for y in range(len(data[0])):
            left = target - data[x][y]
            if left in data[x]:
                flag = True
            else:
                flag = False
    return flag
    
# unfinished: subestsum doesn't work yet
# print(subestsum(0, 9))
