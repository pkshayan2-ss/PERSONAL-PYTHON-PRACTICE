def h3(data):
    half = len(data)//2
    target = int(input("what do u wanna find :"))
    attempts = 1
    while half > 0:
        if target > data[half]:
            data = data[half : ]
            half = len(data) //2
            attempts +=1
        elif target < data[half] :
            data = data[:half]
            half = len(data)//2 
            attempts +=1  
        elif target ==  data[half]:
            print("found the item after", attempts, "tries") 
            break
        else :
            print("target is not in the list")
            break

def h3again(data):
    high = len(data) - 1
    low = 0    
    key = (high + low)//2
    target = int(input("whats ur target : "))
    attempts = 1
    while low <= high:
        if target == data[key]:
            print("target found after", attempts, "times")
            break
        elif target > data[key]:
            low = key + 1
            key = (low + high)//2
            attempts += 1
        elif target < data[key]:
            high = key - 1
            key = (low + high)//2
            attempts +=1
        else:
            print("target isnt in the list sorry")
            break             

def rotate():
    data = [1,2,3,4,5,6,7,8,9]
    key = int(input("whats ur key : "))
    for count in range(key):
        temp = data[len(data) - 1]
        for y in range(len(data) - 1, 0, -1):
            data[y] = data[y - 1]
        data[0] = temp
    print(data)

def cons():
    data = [5,1,2,3,0,4,6]
    length = 1
    for count in range(len(data)):
        item = data[count]
        count = count + 1
        length = 1
        while count < len(data):
            if data[count] == item + 1:
                item += 1
                length += 1
                start = count
                end = count
                count += 1
            else:
                break
    print("consecutive series:", data[start:end + 1])
    print("length of", length)

def freq():
    data = [7, 3, 7, 2, 5, 3, 7, 2, 5, 5, 9, 3, 2, 7, 9]
    freq = []
    sort = []
    largest = data[0]
    for k in range(1,len(data)):
        if data[k] > largest:
            largest = data[k]
    for i in range(largest +1):
        freq.append(0)
    for count in range(len(data)):
        freq[data[count]] +=1
    for j in range(len(freq)):
        for y in range(freq[j]):
            sort.append(j)
    print(sort)

def heavy():
    data = [1,2,1,3,3,2]
    check = True
    i = 0
    while check and i < len(data):
        if data.count(data[i]) >= len(data)//2:
            print(data[i])
            check = False
        else:
            i += 1
    if check :
        print(-1)

def heavy():
    data = [1,2,1,3,3,2]
    count = 0
    check = True
    for count in range(len(data)):
        count = 0
        for y in range(len(data)):
            if data[count] == data[y]:
                count +=1 
        print(data[count], "has appeared", count, "number of times")
        if count >= len(data)//2 :
            print(data[count])
            check = False
            break
    if check :
        print(-1)

def equi():
    data = [-7,1,5,2,-4,3,0]
    left = 0
    right = 0
    check = False
    for count in range(len(data)):
        left = 0
        right = 0
        for y in range(count + 1, len(data)):
            right += data[y]
        if count == 0:
           continue
        else:     
            for i in range(count-1,-1,-1):
                left += data[i] 
        if left == right :
            print(data[count], "at index", count, "is the equilibrium location")
            check = True
    if not check :
        print("no such equilibrium position")

def stock():
    data =  [7,1,5,3,6,4]
    buy =  int(input("what day will u buy the stocks : "))
    sell = int(input("what day do u wanna sell the stocks : "))
    if buy > sell or buy > len(data) or sell > len(data):
        print("invalid input")
    else:
        profit = data[sell - 1] - data[buy -1]
        if profit > 0:
            print("profit of", profit, "after buying on day", buy, " and selling on day", sell)
        elif profit < 0:
            print("loss of", abs(profit), "after buying on day", buy, " and selling on day", sell)   
        else:
            print("no profit nor loss after buying on day", buy, " and selling on day", sell)    

def rain():
    data = [0,1,0,2,1,0,1,3,2,1,2,1]
    total = 0
    for count in range(len(data)):
        left = 0
        right = 0
        for y in range(count):
            if data[y] > left:
                left = data[y]
        for y in range(count + 1, len(data)):
            if data[y] > right:
                right = data[y]
        water = min(left, right) - data[count]
        if water > 0:
            total += water
    print("water trapped:", total)

def spiral():
    r = int(input("Rows: "))
    c = int(input("Columns: "))
    data = []
    for count in range(r * c):
        data.append(int(input("Enter element: ")))
    top = 0
    bottom = r - 1
    left = 0
    right = c - 1
    while top <= bottom and left <= right:
        # Top row: left → right
        for count in range(left, right + 1):
            print(data[top * c + count], end=" ")
        top += 1
        # Right column: top → bottom
        for count in range(top, bottom + 1):
            print(data[count * c + right], end=" ")
        right -= 1
        # Bottom row: right → left
        if top <= bottom:
            for count in range(right, left - 1, -1):
                print(data[bottom * c + count], end=" ")
            bottom -= 1
        # Left column: bottom → top
        if left <= right:
            for count in range(bottom, top - 1, -1):
                print(data[count * c + left], end=" ")
            left += 1

def tripple():
    data = [-1, 0, 1, 2, -1, -4]
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            for k in range(j + 1, len(data)):
                if data[i] + data[j] + data[k] == 0:
                    print("(", data[i], ",", data[j], ",", data[k], ")", end=" ")

def sumtarget():
    data = [1, 4, 20, 3, 10, 5]
    target = int(input("whats ur target : "))
    sum = 0
    check = False
    for count in range(len(data)):
        sum = data[count]
        if not check:
            for y in range(count + 1, len(data)):
                sum += data[y]
                if sum == target:
                    print("target is found from index", count, "to index", y)
                    check = True
                    break
                elif sum > target:
                    break
        else:
            break

def inversion():
    data = [1 ,20, 6, 4 ,5]
    inv = 0
    for i in range(len(data)):
        for j in range(i, len(data)):
            if i < j and data[i] > data[j]:
                inv +=1 
    print(inv)            

def next():
    data = [4,5,2,25,2,2,43,32]
    flag = False
    for count in range(len(data)):
        flag = False
        check = data[count]
        for y in range(count, len(data)):
            if data[y] > check :
                print(data[count], " -> ", data[y])
                flag = True
                break
    if not flag:
        print(data[count], " -> ", "-1")

def short():
    data = [1,1,1,2,2,3,5,5,5]
    array = []
    for count in range(len(data)):
        for y in range(len(data)):
            if data[y] == data[count]:
                if data[count] not in array:
                    array.append(data[count])
    print(array)
    print("new length is", len(array))             

def klargest():
    data = [1,2,3,32,3,433,2,3,2,12,3,57,8]
    key = int(input("which largest element do u want : "))
    largest = data[0]
    secondlargest = -1000
    for k in range(key):
        for count in range(len(data)):
            if data[count] > largest :
                second = largest
                largest = data[count]
    print("kth largest number is,", second)

def sort012():
    data = [2, 0, 2, 1, 1, 0, 2, 1, 0]
    low = 0
    mid = 0
    high = len(data) - 1
    while mid <= high :
        if data[mid] == 0:
            data[low], data[mid] = data[mid], data[low]
            mid +=1
            low +=1
        elif data[mid] == 1:
            mid +=1
        else:
            data[mid], data[high] = data[high], data[mid]
            high -= 1
    print(data)

def consprod():
    data = [1,2,3,4,5,5]
    largestproduct = -1000
    for count in range(len(data)):
        product = data[count]
        for y in range(count +1, len(data)):
            product *= data[y]
            if product > largestproduct:
                largestproduct = product
                start = count
                end = y
            else:
                break    
    print("the largest product is", largestproduct)

def pattern():
    n = int(input("whats ur n : "))
    for count in range(1, n + 1):
        data = (2 * count) - 1
        for k in range(n - count):
            print(" ", end="")
        for k in range(data):
            print("*", end="")
        print()
    for y in range(n - 1, 0, -1):
        data = (2 * y) - 1
        for k in range(n - y):
            print(" ", end="")
        for k in range(data):
            print("*", end="")
        print()

def sort():
    data = [5,3,8,3]
    data2 = [8,1,9]
    array = []
    for count in range(len(data2)):
        data.append(data2[count])
    for k in range(len(data)):
        for i in range(len(data)):
            if data[k] == data[i]:
                if data[i] not in array:
                    array.append(data[i])
    for j in range(len(array)):
        for y in range(len(array) - 1):
            if array[y] > array[y +1]:
                temp = array[y]
                array[y] = array [y + 1]
                array[y + 1] = temp
    print("sorted list : ", array)

def counter():
    data = [4,5,4,6,7,5,8]
    array = []
    for count in range(len(data)):
        for y in range(len(data)):
            if count == y :
                continue
            else:
                if data[count] == data[y]:
                    if data[y] not in array:
                        array.append(data[y])   
    for p in data:
        if p not in array:
            print(p, end=" ")

def equal01():
    data = [0, 1, 0, 0, 1, 1, 0, 1]
    longest = 0
    start = 0
    end = 0
    for count in range(len(data)):
        count = 0
        for y in range(count, len(data)):
            if data[y] == 0:
                count -= 1
            else:
                count += 1
            if count == 0:
                length = y - count + 1
                if length > longest:
                    longest = length
                    start = count
                    end = y
    print("length:", longest)
    print("indices:", start, "to", end)
    print("sub-list:", data[start:end + 1])

def missing():
    n = 7
    array = [1,2,4,5,6,3]
    count = 1
    check = False
    while count <= n:
        check = False
        for count in range(len(array)):
            if count == array[count]:
                check = True
                break
        if not check :
            print(count, " is missing") 
            break   
        count += 1    

def sublist():
    data = [4,7,1,9,2]
    b = [7,1]
    for count in range(len(data) - len(b) + 1):
        check = True
        for k in range(len(b)):
            if data[count + k] != b[k]:
                check = False
                break
        if check:
            print("YES")
            print("index", count, "to", count + len(b) - 1)
            break
    else:
        print("NO")

def merge():
    data = [1,3,4,5,7]
    b = [2,6,8]
    count =1
    array = []
    counter = 0
    largest = 0
    check = False
    for k in range(len(data)):
        if data[k] > largest :
            largest = data[k]
    for i in range(len(b)):
        if b[i] > largest:
            largest = b[i]
    while count <= largest:
        for count in range(len(data)):
            if count == data[count]:
                array.append(count)
                check = True
                break
        if not check :
             if counter == len(b):
                    break
             else:
                  array.append(b[counter])
                  counter +=1
             if counter == len(b):
                break
        count +=1                     
    print(array)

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

def sumtarget():
    target = int(input("whats the target : "))
    data = [2,7,4,5,1,3]
    for count in range(len(data)):
        for y in range(count +1,len(data)):
            if data[count] + data[y] == target :
                print("(",data[count],",",data[y],")")

def leftist():
    data = [1,2,3,4,5,6,7,8,10]
    temp  = data[len(data) - 1]
    data[len(data) - 1] = data[0]
    count = 1
    for count in range(len(data) - 2):
        data[count] = data[count]
        count +=1 
    data[len(data) - 2] = temp
    print(data)

def zeros():
    data = [0,3,0,5,7,0,2]
    count = 0
    count = 0
    while count < len(data):
        if data[count] == 0:
            data.pop(count)
            count +=1
            count = 0
        else:    
            count += 1   
    for u in range(count):        
        data.append(0)
    print(data)        

def sumrun():
    data = [3,1,4,1,5]
    for i in range(1, len(data)):
        data[i] += data[i - 1]
    print(data)  

def leader():
    leader = []
    data = [16, 17, 4, 3, 5, 2]
    check = False
    for count in range(len(data)):
        for y in range(count + 1,len(data)):
            if data[count] > data[y]:
                check = True
            else:
                check = False 
                break   
        if check :
            leader.append(data[count])
    print(leader)

def paliez():
    data = [1, 2, 3, 2,1]
    if data == data[::-1]:
        print("palindrome")
    else:
        print("no baby")

def floyd():
    n = int(input("whats the triangle : "))
    count = 1
    number = 1
    while count <= n:
        for count in range(count):
            print(number, end=" ")
            number +=1 
        print()    
        count +=1

def pattern2():
    n = int(input("pyramid length : "))
    count = 1
    space = n-1
    stars = 1
    while count <= n:
        for count in range(space):
            print(" ", end="")
        for y in range(stars):
            print("*", end="")
        print()    
        space -=1
        count += 1
        stars +=2 

def prime():
    n = int(input("whats ur range : "))
    check = False
    prime = [2]
    for count in range(3, n + 1):
        for y in range(2,count):
            if y == count:
                continue
            else:
                if count % y == 0:
                    check = False
                    break
                else:
                    check = True
        if check:
            prime.append(count)
    for i in range(len(prime)):
        print(prime[i])

def perfect():
    array = []
    while True:
        n = int(input("whats ur input : "))
        if n == 0:
            break
        array.append(n)
    for num in array :
        if num <= 0:
            continue
        factor = []
        for count in range(1,num):
            if num % count ==0:
                factor.append(count)
        if sum(factor) == num:
            print(num, "is a perfect number.")        

def armstrong():
    data = [153,370,200,371,407] 
    new = []
    total = 0
    for num in data:
        new = []
        total = 0
        for count in range(len(str(num))):
            new.append(str(num)[count])
        for count in range(len(new)):
            total += int(new[count])**3    
        if total == num :
            print(num,"is an armstrong number")

def streak():
    count = 1
    largest = 1
    data = [1,1,2,2,2,3,2,2]
    for count in range(len(data)):
        count = 1
        for y in range(count + 1,len(data)):
            if data[count] == data[y]:
                count +=1
                if count > largest :
                    largest = count
                    value = data[count]
            else:
                break        
    print("the value with the longest run is", value, " with length", largest)

def negative():
    data = [-1,2,32,-2,-2,3,32]
    array = []
    count = 0
    for count in range(len(data)):
        if data[count] > 0:
            array.append(data[count])
    while count < len(data):
        if data[count] > 0:
            data.pop(count)
            count = 0 
        else:
            count +=1 
    for count in range(len(array)):
        data.append(array[count]) 
    print(data)          

def compress(s):    #IMPORTANT
    result = ""
    current = s[0]
    run = 1
    for ch in s[1:]:
        if ch == current:
            run += 1
        else:
            result += current + (str(run) if run > 1 else "")
            current = ch
            run = 1
    result += current + (str(run) if run > 1 else "") 
    return result

def quiz():
    password = input("Enter password: ")
    while password != "python123":
        print("Incorrect password.")
        password = (input("Re-enter password: "))
    print("Access Granted")

def importantprac():   #IMP
    data = input("whats ur input : ")
    current = data[0]
    count = 1 
    result = ""
    for ch in data[1:]:
        if ch == current:
            count +=1
        else:
                result += current + (str(count) if count > 1 else "")
                current = ch
                count = 1
    result += current + (str(count) if count >1 else "")
    print(result)

def repeat(): 
    data = [4, 2, 4, 7, 2, 4, 9, 7, 2]
    array = []
    arrayindex = 0
    count = 0
    for count in range(len(data)):
        count = 0
        if data[count] not in array:
            array.append(data[count])
            for i in range(len(data)):
                if data[count] == data[i]:
                    count +=1 
            print(array[arrayindex], " :", count)
            arrayindex += 1
        else:
            continue            

def cons():      
    data = data = [2, 4, 6, 3, 5, 7, 8, 2, 9]
    check = False
    count = 0
    while not check:
        for y in range(count + 1,len(data)):
            if y == len(data):
                check = True
                break
            else:    
                if data[y] > data[count]:
                    next = data[y]
                    start  = count
                    end = y
                else:
                    continue
        count +=1        
    print("consec streak :", data[start:end +1])

def sublist():   
    a = [4, 7, 2, 9, 5]
    b = [7, 2, 9]
    found = False
    for x in range(len(a) - len(b) + 1):
        count = 0
        for y in range(len(b)):
            if a[x + y] == b[y]:
                count += 1
        if count == len(b):
            found = True
    print(found)

def pop():
    data = [0,4,0,2,7,0,3]
    count = 0
    run = 0
    while 0 in data:
        if data[count] == 0:
            data.pop(count)
            run +=1 
        count +=1  
    for x in range(run):
        data.append(0)       
    print(data)        

def peak():
    data = [2, 5, 3, 7, 4, 6, 1]
    for x in range(1,len(data) - 1):
        if data[x] > data[x + 1] and data[x] > data[x - 1]:
            print(data[x])

def duplicates():
    data = [4,4,2,5,6,75,4,2,1,1]
    array = []
    for x in range(len(data)):
            if data[x] not in array:
                array.append(data[x])
    print(array)                

def sortcount():
    count = 0
    data = [5, 3, 8, 1, 4, 2]
    for x in range(len(data)):
        for y in range(len(data) - 1):
            if data[y] > data[y + 1]:
                temp = data[y]
                data[y] = data[y + 1]
                data[y +1] = temp 
                count += 1
    print("sorted list", data)
    print("sorts :", count)

def equi():
    sumright = 0
    sumleft = 0
    data = [1, 3, 5, 2, 2]
    for x in range(1,len(data)):
        sumright = 0
        sumleft = 0
        for i in range(x):
            sumleft += data[i]
        for r in range(x+1,len(data)):
            sumright += data[r] 
        if sumleft == sumright:
            print("equilibrium is at", data[x])

def first():
    data = [4, 7, 2, 9, 7, 5, 2]
    check = False
    for x in range(len(data)):
        if check:
            break 
        else:
            for y in range(x + 1, len(data)):
                if data[x] == data[y]:
                    print("first duplicate :", data[x])
                    check = True
                    break
    if not check :
        print("no repeats in the array.") 

def reverse():
    data = [1, 2, 3, 4, 5, 6]
    for x in range(0,len(data) - 1, 2):
        temp = data[x]
        data[x] = data[x + 1]
        data[x + 1] = temp
    print(data)     

def longestseq():
    data = [2, 2, 2, 5, 5, 3, 3, 3, 3, 7]
    end = 0
    start = 0
    largest = 0
    count = 1
    for x in range(0, len(data), count):
        count = 1
        for y in range(x + 1, len(data)):
            if data[x] == data[y]:
                count +=1 
                if count > largest :
                    largest = count
                    start = x
                    end = y
            else:
                break
    print("longest sequence is", data[start: end + 1])

def common():
    data = [4,7,2,9,5]
    b = [3,7,5,8,2]
    array = []
    for x in range(len(data)):
        for y in range(len(b)):
            if data[x] == b[y]:
                if data[x] not in array:
                    array.append(data[x])
    print("commons are : ")
    if len(array) >= 1:
        for i in range(len(array)):
            print(array[i])
    else:
        print("none")

def movenonzero():
    data = [4,-2,7,-5,3,-2,8]
    array = []
    for num in data:
        if num > 0:
            data.remove(num)
            array.append(num)
    if len(array) >= 1:
        for x in range(len(array)):
            data.append(array[x])
    else:
        print("no nonzeros in list")
    print(data)

def missing():
    count = 1
    data = [1,2,3,5,6]
    for x in range(len(data)):
        if data[x] == count:
            count +=1
        else:
            print("missing :", count)
            break

def removecons():
    data = [1,1,2,2,2,3,1,1,1]
    for x in range(len(data) - 1):
        y = x + 1
        while y < len(data):
            if data[x] == data[y]:
                data.pop(y)
            else:
                break
    print(data)  

def largestdiff():
    data = [7,2,9,4,1,8]
    largestdif = 0
    for x in range(len(data) -1):
        dif = data[x+1] - data[x]
        if dif >largestdif:
            largestdif = dif
    print("largest difference :", largestdif)        

def continoustarget ():
    start = 0
    end = 0
    data = [4,7,1,9,2,6,3]
    target = int(input("target : "))
    check = False
    sum = 0
    for x in range(len(data)):
        sum = data[x]
        if check :
            break
        else:
            for y in range(x + 1,len(data)):
                sum += data[y]
                if sum == target:
                    start = x
                    end = y
                    check = True
                    break
                elif sum<target:
                    continue
                else:
                    break
    if check :
        print(data[start : end + 1])
    else:
        print("false")
