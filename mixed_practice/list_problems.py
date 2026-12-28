def valley():
    data = [4, 7, 9, 6, 3, 5, 8, 10, 7, 2, 4, 6, 1]
    valley = []
    peak = []
    for x in range(1,len(data) - 1):
        if data[x] > data[x - 1] and data[x] > data[x + 1]:
            peak.append(data[x])
        elif data[x] < data[x - 1] and data[x] < data[x +1]:
            valley.append(data[x])
    print(peak)
    print(valley)
    count = 0
    while count < len(peak) and count < len(valley):
        dif = peak[count] - valley[count]
        count += 1
        print("differnce between peak and latter valley is", dif)
    start = 0
    end = 1
    longest = 1
    for a in range(len(data) - 1):
        current = 1
        for y in range(a + 1, len(data)):
            if data[y] > data[y - 1]:
                current += 1
            else:
                break
        if current > longest:
            longest = current
            start = a
            end = a + current
    startlow = 0
    endlow = 1
    longestlow = 1
    for a in range(len(data) - 1):
        currentlow = 1
        for z in range(a + 1, len(data)):
            if data[z] < data[z - 1]:
                currentlow += 1
            else:
                break
        if currentlow > longestlow:
            longestlow = currentlow
            startlow = a
            endlow = a + currentlow
    print("the largest increasing sequence is", data[start:end])
    print("increasing seq has length", longest)
    print("the largest decreasing sequence is", data[startlow:endlow])
    print("decreasing seq has length", longestlow)

def analysis():
    marks = [72, 81, 65, 91, 88, 54, 73, 95, 67, 82, 91, 76]
    largest = -10001
    large = -1000
    total = 0
    smallest = 99999
    largestdif = -1000
    above = []
    for x in range(len(marks)):
        total += marks[x]
        if marks[x] > largest :
            large = largest 
            largest = marks[x]
        if marks[x] < smallest:
            smallest = marks[x]
    for y in range(len(marks)):
        if marks[y] == largest :
            print("the largest is", largest, "and its index is", y)
        if marks[y] == large:
            print("the second largest is", large, "and its index is", y)   
        if marks[y] == smallest :
            print("the smallest is", smallest, "and its index is", y)  
    for z in range(len(marks)):
        if marks[z] > total/len(marks):
            above.append(marks[z])
    for a in range(1, len(marks)):
        difference = marks[a] - marks[a - 1]
        if difference < 0:
            difference = abs(difference)
        if difference > largestdif:
            largestdif = difference
            start = a - 1
            end = a
    print("the biggest jump is", largestdif," from ", marks[start], " to ", marks[end])       

def comparison():
    store1 = [12, 5, 8, 12, 3, 7, 5, 10]
    store2 = [5, 9, 12, 4, 7, 7, 10, 2]
    count = 0
    uni1 = []
    uni2 = []
    both = []
    lots = -1
    less = 999
    while count < len(store1) and count < len(store2):
        if store1[count] in store2:
            if store1[count] not in both:
                both.append(store1[count])
        elif store1[count] not in store2:
            uni1.append(store1[count])
        if store2[count] not in store1:
            uni2.append(store2[count])
        count +=1   
    count = 0
    while count < len(store2) and count < len(store1):
        s1 = 0
        s2 = 0
        if store1[count] in both :
            for x in range(len(store1)):
                if store1[count] == store1[x]:
                    s1 +=1       
            for y in range(len(store2)):
                if store2[count] == store2[y]:
                    s2 += 1
            total = s1 + s2
            if total > lots:
                lots = total
                lotitem = store1[count]
            if total < less:
                less = total
                lessitem = store1[count]            
        count +=1
    print("product with the highest inventory :",lotitem) 
    print("this many items :", lots)
    print("product with the lowest inventory :",lessitem) 
    print("this many items :", less)
    print("items unique to store 1 :", uni1)
    print("items unique to store 2 :", uni2)
    if len(uni1) == len(uni2):
        print("same number of unique items")
    else:
        print("not equal number of unique items in both stores")    

def seat():
    data = [1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1]
    occ = 0
    empty = 0
    seriesemp = 1
    seriesocc = 1
    tempocc = 0
    tempemp = 0
    array = []
    start = 0
    end = 0
    emppair = []
    largestgap = 0
    for x in range(len(data)):
        if data[x] == 1:
            occ+=1 
        else:
            empty+=1
    for y in range(1,len(data)):         
            if data[y] == data[y - 1] and data[y] == 0:
                seriesemp += 1
                if seriesemp > tempemp :
                    tempemp = seriesemp
            else:
                seriesemp = 1
            if data[y] == data[y - 1] and data[y] == 1:
                seriesocc +=1 
                if seriesocc > tempocc :
                    tempocc = seriesocc
            else:
                seriesocc = 1
            if data[y - 1] == 1 and data[y +1] == 1:
                array.append(y)               
    for z in range(len(data)):
        if data[x] == 1:
            temp = x
        for i in range(temp + 1, len(data)):
            if data[i] == 1:
                difference = i - temp
                if difference > largestgap:
                    largestgap = difference
                    break
                else:
                    break
    print("biggest gap between 2 occupied seats is", largestgap)
    print("the largest series of empty seats is", tempemp)
    print("the largest series of occ seats is", tempocc)

def number():
    data = [3, 8, 4, 8, 5, 3, 9, 4, 4, 7]
    check = False
    largestgap = 0
    for x in range(len(data)):
        if check :
            break
        else:
            for y in range(x + 1,len(data)):
                if data[x] == data[y]:
                    print("first repeated number is", data[x])
                    check = True
                    break
    for z in range(len(data)):
        for a in range(z + 1,len(data)):
            if data[z] == data[a]:
                print("distance between first and last entry is", a -z, "for number", data[z])
                if a - z > largestgap:
                    largestgap = a - z
                    item = data[z]
    print("the number with the largest gap is",item,"with a distance of", largestgap)

def distinct():
    largest = -1000
    secondlargest = -100
    thirdlargest = -10000
    array = [8,3,8,5,10,5,7]
    data = []
    for x in range(len(array)):
        if array[x] not in data:
            data.append(array[x])
    if len(data) < 3:
        print(-1)
    else:
        for x in range(len(data)):
            if data[x] > largest :
                thirdlargest = secondlargest
                secondlargest = largest
                largest = data[x]
            elif data[x] > secondlargest:
                thirdlargest = secondlargest
                secondlargest = data[x]
            elif data[x] > thirdlargest:
                thirdlargest = data[x]        
    print("third largest distinct number is", thirdlargest)

def longestcon():
    largest = 1
    count =1
    array = [4,4,2,2,2,7,7,1]
    for x in range(len(array)):
        count = 1
        for y in range(x + 1,len(array)):
            if array[x] == array[y]:
                count +=1
                if count > largest :
                    largest = count
                    start = x
                    end = y
    print(array[start : end+1], "is the longest cons series with length", largest)

def maxdif():
    array = [12,5,19,3,8]
    largest = -1000
    smallest = 9999
    for x in range(len(array)):
        if array[x] > largest:
            largest = array[x]
        if array[x] < smallest:
            smallest = array[x]
    print("the differnce between the largest and smallest number is", largest - smallest)

def duplicate():
    data = [4,2,4,7,2,9,7]
    count = 0
    next = 1
    while count < len(data):
        next = count + 1
        while next < len(data):
            if data[count] == data[next]:
                data.pop(next) 
            next += 1
        count+=1    
    print(data)

def closesttarget():
    array = [4,10,7,2,13]
    target = int(input("whats ur target : "))
    biggestdif = target - array[0]
    for x in range(1,len(array)):
        if abs(target - array[x]) < biggestdif:
            biggestdif = target - array[x]
            temp = x
    print("the closest element is", array[temp], "with the difference of",biggestdif)

def eligible (gpa):
    if gpa >= 2.5:
        return True
    return False
def find_course(course, courses):
    if course in courses:
        return courses.index(course)
    return False
def get_priority(gpas):
    highest = 2.4
    order = []
    while True:
        for x in range(len(gpas)):
            if gpas[x] > highest:
                highest = gpas[x]
        gpas.remove(highest)
        if highest not in order:
            order.append(x)
        highest = 2.4
        print(order)        
def find_course(course, courses):
    for i in range(len(courses)):
        if courses[i] == course:
            return i
    return -1

def char_frequency(password, chara):
    count = 0
    for char in password:
        if char == chara:
            count +=1
    return count 

def same_characters(p1, p2):
    for char in p1:
        if char_frequency(p1,char) == char_frequency(p2,char):
            continue
        else:
            return False
    return True

def similarity_score(p1, p2):
    count = 0
    score = 0
    while count < len(p1) and count < len(p2):
        if p1[count] == p2[count]:
            score += 1
        count +=1     
    return score

def most_similar(passwords):
    index1 = -1
    index2 = -1
    scores = 0
    highest = -1
    for x in range(len(passwords)):
        scores = 0
        for y in range(len(passwords)):
            if y == x :
                continue
            else:
                scores =  similarity_score(passwords[x],passwords[y])
                if scores > highest:
                    highest = scores
                    index1 = x
                    index2 = y
    return index1, index2, highest
print(most_similar(passwords = ["abcde", "abfde", "xyzde", "abcxy"]))
