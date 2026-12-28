def sumavg():
    sum = 0
    large = -1000
    smol = 9999
    for x in range(100):
        num = int(input("whats the num : "))
        sum += num
        if num > large :
            large = num   
        if num == 0:
            break 
        if num < smol:
            smol = num 
    avg = sum/x
    print("the sum is", sum)
    print("the average is", avg)
    print("the maximum is", large)
    print("the smallest is", smol)

def rev():
    data = [1,2,3,4,5]
    count = 0
    for x in range(len(data) - 1, len(data)//2 - 1, -1):
        temp = data[count]
        data[count] = data[x]
        data[x] = temp
        count += 1 
    print(data)

def target():
    data = [1,2,3,4,5,6,7,8,9]
    check = False
    size = int(input("whats ur size :"))
    for x in range(len(data)):
        if data[x] == size:
            print("found on index", x)
            check = True
            break
    if not check :
        print("-1")

def remove_duplicates(data):
    i = 0
    while i < len(data):
        if data.count(data[i]) > 1:
            data.remove(data[i])
        else:
            i += 1
    print(data)

def unique():
    data = []
    count = 0
    for x in range(100):
        num = float(input("input a number : "))
        data.append(num)
        if num == 0:
            break
        else:
            if data.count(data[x]) == 1:
                print(int(data[x]))
                count +=1
    print("unique numbers : ", count)            

def rotate():
    data = [1,2,3,4,5,6,7,8,9]
    key = int(input("whats ur key : "))
    for x in range(key):
        temp = data[len(data) - 1]
        for y in range(len(data) - 1, 0, -1):
            data[y] = data[y - 1]
        data[0] = temp
    print(data)

def primelist():
    data = [1,2,3,4,5,6,7,8,9,10,1,2,3,344,11,17,2]
    for x in range(len(data)):
        check = data[x]
        checkp = False
        if check == 1:
            continue
        for y in range(2, check):
            if check % y == 0:
                checkp = True
                break
        if not checkp:
            print(check, "is a prime number.")

def seclarge(data):
    largest = 0
    second = 0
    for x in range(len(data)):
        if data.count(data[x]) == 1:
            if data[x] > largest:
                second = largest
                largest = data[x]
            elif data[x] > second:
                second = data[x]    
    if largest == second:
        print("largest doensnt exist")
    else:    
        print("the second largest unique is", second)

def maximum():
    data = [-2, 3, 5, -1, 2, -6, 4]
    maxsum = data[0]
    start = 0
    end = 0
    for x in range(len(data)):
        total = 0
        for y in range(x, len(data)):
            total += data[y]
            if total > maxsum:
                maxsum = total
                start = x
                end = y
    print("Maximum sum:", maxsum)
    print("Sub-list:", data[start:end + 1])

def pal():
    data = [1,2,2,1,2]
    if data == data[::-1]:
        print("palindrome")
    else:
        print("not a palindrome")

def frequenc():
    data = [1,2,3,4,5,6,7,7,7]
    for x in range(len(data)):
        print(data[x], "occurs", data.count(data[x]), "times")

def cont(data):
    maxsum = data[0]
    start = 0
    end = 0
    for x in range(len(data)):
        total = 0
        for y in range(x,len(data)):
            total += data[y]
            if total > maxsum:
                maxsum = total
                start = x
                end = y 
    print("the maximum contigious sum is", maxsum)
    print("the array from where this sum comes from : ", data[start : end + 1])

def zeros():
    data = [0, 1, 0, 3, 12]
    count = 0
    for x in range(len(data)):
        if data[x] != 0:
            temp = data[count]
            data[count] = data[x]
            data[x] = temp
            count += 1
    print(data)

def counting():
    data = [3,4,5,2,3,4,5,6,1]
    longest = 1
    for x in range(len(data)):
        count = data[x]
        length = 1
        for y in range(x, len(data) - 1):
            item = data[y + 1]
            if item > count:
                count = item
                length += 1
                if length > longest:
                    longest = length
                    start = x
                    end = y + 1
            else:
                break
    print("length", longest)
    print("the array is", data[start:end + 1])

def con3():
    data = [4,-2,7,1,-5,8,3]
    maxsum = data[4]
    for x in range(len(data) -3):
        total = 0
        for y in range(x,x + 3):
            total += data[y]
        if total > maxsum:
            maxsum = total
            start = x
            end = y
    print("the largest 3 number sum is :", maxsum)
    print(data[start : end + 1])

def longpal():
   longest = 0
   data = input("whats ur string : ")
   for x in range(len(data)):
        total = data[x]
        for y in range(x,len(data) - 1):
                total += data[y + 1]
                if total == total [::-1]:
                    if len(total) > longest:
                        longest = len(total)
                        pal = total
   print("the largest palindrome is", pal)

def find_longest_consecutive_repeat(data):
    for length in range(len(data) // 2, 0, -1):
        for i in range(len(data) - 2 * length + 1):
            sub1 = data[i : i + length]
            sub2 = data[i + length : i + 2 * length]
            if sub1 == sub2:
                print(sub1)   

def rep():
    data = [4, 2, 4, 5, 2, 7, 5, 8,8,8,2]
    i = 0
    while i < len(data):
        if data[i] in data[:i]:
            data.pop(i) 
        else:
            i += 1  
    print(data)  

def missing():
    data = [1,2,3,4,5,6,7,8,9,10,11,12,13,15]
    count = 1
    for x in range(len(data)):
        if data[x] == count:
            count +=1
        else:
            miss = count
    print("missing :", miss)        

def target():
    data = [4,7,1,9,3,6]
    target = 10 
    for x in range(len(data)):
        for y in range(x + 1,len(data)) :       
            sum = data[x] + data[y]
            if sum == target:
                print(data[x], "+", data[y], "=", target)

def dif():
    data = [3,17,2,9,25,4]  
    largest = 0
    closest = 9999
    for bubble in range (len(data)):
        for z in range(len(data) - 1):
            if data[z]  > data[z + 1]:
                temp = data[z]
                data[z] = data[z+1]
                data[z + 1] = temp
    print(data)            
    for x in range(len(data)):
        check = data[x]
        for y in range(x + 1, len(data)):
            item = data[y]
            dif =  item - check
            if dif < closest :
                closest = dif 
            elif item - check < closest :
                closest = item - check   
            if dif > largest:
                largest = dif
            elif item - check > largest :
                largest = item - check
    print("closest numbers are from diff", closest)
    print("largest differnece is", largest)

def half():
    data = [2,2,1,2,3,2,2]
    check = True
    for x in range(len(data)):
        if data.count(data[x]) > len(data)//2:
            found = data[x]
            check = False
        else:
            continue
    if not check :
        print(found) 
    else:
        print("majority not found")           

def freq2():
    data = [4, 4, 2, 7, 2, 4, 7, 9, 2]
    uni = []          
    most = 0   
    mostfr = 0
    for num in data:
        if num not in uni:
            uni.append(num) 
    for val in uni:
        freq = 0
        for x in data:
            if x == val:
                freq +=1
        print(val , ":", freq, "times")
        if freq > most:
            most = freq
            mostfr = val
    print("most frequent is", mostfr)

def lsr():
    data = [1,2,3,4,5,6]
    k = 14
    for x in range(k):
        temp = data[len(data) - 1]
        for y in range(len(data) - 1, 0, -1):
            data[y] = data[y - 1]
        data[0] = temp
    print(data)
