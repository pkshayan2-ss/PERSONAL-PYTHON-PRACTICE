def ini():
    col = 3
    row = 3
    data =[[0]*col for x in range(row)]  
    print(data)
    for x in range(len(data)):           #number of rows = len(array)
        for y in range(col):
            print(data[x][y])

def transpose():
    array = [[1,2,3],
             [4,5,6]]
    # Unpacks the rows and zips them together
    transpose = [list(row) for row in zip(*array)]
    print(transpose)
    # Output: [[1, 4], [2, 5], [3, 6]]

def result():
    total = 0
    longest = 0
    array  =[[100,90,90],
             [89,90,89],
             [70,100,81]]
    for x in range(len(array)):
        total = 0
        for y in range(3):
            total += array[x][y]
        avg = total/3
        if total > longest:
            longest = total
            temp = x
    if temp == 0:
        print("shayan is the topper with an sum score of",avg)
    elif temp == 1:
        print("studnet 2 has the highest")
    else:
        print("student 3 has the highest")

def transp():
    data = [[1, 2, 3],
            [4, 5, 6]]
    transpose = []
    for x in range(len(data[0])):
        row = []
        for y in range(len(data)):
            row.append(data[y][x])
        transpose.append(row)

def sums():
    data = [[1,2,3],
            [4,5,6]]
    colsum = 0
    rowsum = 0
    print("row sum :", end=" ")
    for x in range(len(data)):
        rowsum = 0
        for num in data[x]:
            rowsum += num
        print(rowsum,end=" ")
    print('')
    print("col sum :")
    for y in range(len(data[0])):
        colsum = 0
        for i in range(len(data)):
            colsum += data[i][y]
        print(colsum)        

def diagonal():
    data =  [[2,2,1],
             [3,5,4],
             [6,1,8]]
    diasum = 0
    count = 0
    antisum = 0
    while count < len(data):
        diasum += data[count][count]
        count += 1        
    print("diagonal sum is :",diasum)
    newcount = 0
    for x in range(count - 1,-1,-1):
        antisum += data[newcount][x]
        newcount += 1
    print("antidiagonal sum is :",antisum)

def saddle():
    data = [[1,2,3],
            [4,5,6],
            [7,8,9]]
    found = False
    for x in range(len(data)):
        smallest = True
        largest = True
        for y in range(len(data[x])):
            for j in range(len(data[x])):
                if data[x][y] > data[x][j]:
                    smallest = False
            for o in range(len(data[x])):
                if data[o][y] > data[x][y]:
                    largest = False
            if smallest and largest:
                print("saddle :", data[x][y])
                found = True
    if not found:
        print("no saddle sadly")

def tictactoe():
    data = [["x","o","x"],
            ["o","x","o"],
            ["o","o","x"]]
    for x in range(len(data)):
        for y in range(len(data[x])):
            con = True      
            con2 = True
            con3 = False

            for i in range(len(data[x])):         
                if data[x][i] != data[x][y]:
                    con = False
                    break

            for j in range(len(data)):             
                if data[j][y] != data[x][y]:
                    con2 = False
                    break

            if x == y:                             
                con3 = True
                for k in range(3):
                    if data[k][k] != data[x][y]:
                        con3 = False
                        break
            if x + y == 2 and not con3:
                con3 = True
                for k in range(3):
                    if data[k][2 - k] != data[x][y]:
                        con3 = False
                        break

            if con or con2 or con3:                
                print(data[x][y], "wins")
                return                             

def remove_negatives():
    data = [
            [4, -2, 7],
            [-5, 8, -1],
            [3, -6, 9]]
    for x in range(len(data)):
        for y in range(len(data[x])):
            if data[x][y] < 0:
                data[x][y] = 0
    print(data)

def avg():
    data = [
        [2, 4, 9],
        [10, 20, 30],
        [5, 5, 5]
    ]    
    sum = 0 
    average = 0  
    count = 0
    for x in range(len(data)):
        sum = 0
        average = 0
        count = 0
        for y in range(len(data[x])):
            sum += data[x][y]
        average = sum/len(data[x])   
        for i in range(len(data[x])):
            if data[x][i] > average:
                count += 1
        print("ROW", x, "has", count, "numbers greater than the row average")        

def reverse():
    data = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]]
    print(data)
    for x in range(len(data)):
        count = 0
        reverse = len(data[x]) - 1
        temp = data[x][0]
        while count < len(data[x]):
            if reverse == 0:
                data[x][count] = temp
            else:    
                data[x][count] = data[x][reverse]
            reverse -= 1
            count += 1
    print(data)        

def secondbig():
    data = [
    [9,9,9],
    [9,9,9],
    [9,9,7]]
    largest = data[0][0]
    secondlargest = largest - 1000
    flag = False
    for x in range(len(data)):
        for y in range(len(data[x])):
            if data[x][y] > largest :
                secondlargest = largest
                largest = data[x][y]
            elif data[x][y] > secondlargest:
                if data[x][y] == largest:
                    continue
                else:
                 secondlargest = data[x][y]    
                 flag = True
    if flag:                 
        print("second largest :", secondlargest)
    else:
        print("not found")    

def trap():
    data = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]]
    for x in range(len(data)):
            temp = data[x][len(data) -1]
            data[x][len(data) - 1] = data[x][0]
            data[x][0] = temp
    for i in range(len(data)):
        print(data[i])

def mosteven():
    data = [
    [2, 5, 8],
    [4, 6, 10],
    [12, 3, 6]]
    largest = 0
    row = 0
    for x in range(len(data)):
        count = 0
        for y in range(len(data[x])):
            if data[x][y] % 2 == 0:
                count += 1
        if count > largest:
            largest = count 
            row = x    
    print("row index :", row)
    print("even numbers :", largest)

def increasing():
    data = [
    [1, 3, 134567],
    [-1, 0, 10000],
    [3, 6, 6]]
    for x in range(len(data)):
        for y in range(len(data[x]) -1):
            if data[x][y+1] > data[x][y]:
                continue
            else:
                return False
    return True

def local_peak():
    data = [
        [1, 2, 3],
        [4, 9, 5],
        [6, 7, 8]]
    for x in range(len(data)):
        for y in range(len(data[x])):
            peak = True
            # Check top
            if x > 0:
                if data[x-1][y] >= data[x][y]:
                    peak = False
            # Check bottom
            if x < len(data)-1:
                if data[x+1][y] >= data[x][y]:
                    peak = False
            # Check left
            if y > 0:
                if data[x][y-1] >= data[x][y]:
                    peak = False
            # Check right
            if y < len(data[x])-1:
                if data[x][y+1] >= data[x][y]:
                    peak = False
            if peak:
                print(data[x][y], "at", (x, y))

def transpose():
    data = [[3, 7, 2, 9],
            [5, 1, 8, 4],
            [6, 0, 3, 7],
            [2, 9, 5, 1]]
    data1 = []
    for x in range(4):
        row = []
        count = 0
        while count < len(data):
            row.append(data[count][x])
            count += 1
        data1.append(row)
    for p in range(len(data1)):
        print(data1[p])

def addition():
    A = [[3, 7, 2, 9],
        [5, 1, 8, 4],
        [6, 0, 3, 7]]
    B = [[4, 2, 6, 1],
        [3, 9, 2, 5],
        [8, 4, 7, 2]]
    result = []
    for x in range(len(A)):
        row = []
        for y in range(len(A[x])):
            row.append(A[x][y] + B[x][y])
        result.append(row)
    for p in range(len(result)):
        print(result[p])

def symmetry():
    data = [   
    [1, 3, 5, 7],
    [3, 2, 6, 8],
    [5, 6, 4, 9],
    [7, 8, 9, 1]
]
    transpose = []
    for x in range(len(data)):
        row = []
        count = 0
        while count<len(data):
            row.append(data[count][x])
            count +=1 
        transpose.append(row)
    if transpose == data:
        print("symmetric")
    else:
        print("boooo")

def multiplication():
    A = [[1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 1, 2, 3]]
    B = [[1, 2, 3, 4, 5],
        [2, 3, 4, 5, 6],
        [3, 4, 5, 6, 7],
        [4, 5, 6, 7, 8]]
    result = []
    for x in range(len(A)):           # 3 rows
        row = []
        for y in range(len(B[0])):    # 5 columns
            total = 0
            for k in range(len(B)):   # 4 multiplications
                total += A[x][k] * B[k][y] # IMPORTANT 
            row.append(total)
        result.append(row)
    print(result)

def display(board):
    for x in range(3):
        print(" | ".join(board[x]))
        if x < 2:
            print("---------")
def checkwin(board, player):
    for x in range(3):
        if board[x][0] == player and board[x][1] == player and board[x][2] == player:
            return True
    for y in range(3):
        if board[0][y] == player and board[1][y] == player and board[2][y] == player:
            return True
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True
    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True
    return False
def play():
    board = [[" ", " ", " "],
             [" ", " ", " "],
             [" ", " ", " "]]
    player = "X"
    moves = 0
    while True:
        display(board)
        print("Player", player)
        row = int(input("Enter row (1-3): ")) - 1
        col = int(input("Enter column (1-3): ")) - 1
        if row < 0 or row > 2 or col < 0 or col > 2:
            print("Invalid position!")
            continue
        if board[row][col] != " ":
            print("Position already occupied!")
            continue
        board[row][col] = player
        moves += 1
        if checkwin(board, player):
            display(board)
            print("Player", player, "wins!")
            break
        if moves == 9:
            display(board)
            print("It's a draw!")
            break
        if player == "X":
            player = "O"
        else:
            player = "X"

def finishcheck(board,player):
    for x in range(3):
        if board[x][0] == player and board[x][1] == player and board[x][2] == player:
            return True
    for y in range(3):
        if board[0][y] == player and board[1][y] == player and board[2][y] == player:
            return True
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True
    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True
    return False
def tictactoe():
    player = "X"
    moves = 0
    board = [["","",""],
             ["","",""],
             ["","",""]]
    while True:
        display(board)
        print("PLAYER", player)
        row = int(input("which row is urs : ")) - 1
        col = int(input("which col is urs : ")) - 1
        if board[row][col] != "":
            print("occupied position")
            continue
        if row>2 or row <0 or col > 2 or col < 0:
            print("invalid position") 
            continue
        board[row][col] = player   
        moves += 1
        if finishcheck(board,player):
            display(board)
            print("player", player, "wins") 
            break   
        if moves == 9:
            display(board)
            print("draw")
            break
        if player == "X":
            player = "O"
        else:
            player = "X"    

def maxones():
    data = [
    [1, 0, 1],
    [1, 1, 1],
    [0, 1, 0]]
    count = 0
    most = 0
    for x in range(len(data)):
        count = 0
        for y in range(len(data[x])):        
            if data[x][y] == 1:
                count +=1
            if count > most:
                most = count
                most1 = x
    print("row with the most ones is row number", most1)   

def boundarysum():
    data = [
    [-3, 2, 5, 1],
    [4, 10, 20, -2],
    [7, 30, 40, 6],
    [8, -1, 3, -4]
]
    boundary = 0
    for x in range(len(data)):
        boundary += data[x][0]
        boundary += data[x][len(data[0]) - 1]
    if len(data) == 2:
        return boundary    
    for y in range(len(data[0])):
        if y == 0 or y == len(data[0]) -1:
            continue
        else:
            boundary += data[0][y]
            boundary += data[len(data) - 1][y]
    return boundary 

def theboard(board):
    for x in range(3):
        print(" | ".join(board[x]))
        if x<2:
            print("--------")
def winner(board,player):
    for x in range(3):
        if board[x][0] == player and board[x][1] == player and board[x][2] == player:
            return True
    for y in range(3):
        if board[0][y] == player and board[1][y] == player and board[2][y]:
            return True
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True
    if board[0][2] == player and board[1][1] == player and board[2][0] == player :
        return True
    return False
def game():
    player = "X"
    moves = 0
    board = [["","",""],
             ["","",""],
             ["","",""]]
    while True:
        display(board)
        print("PLAYER", player)
        row = int(input("which row is urs : ")) - 1
        col = int(input("which col is urs : ")) - 1
        if row>2 or row <0 or col > 2 or col < 0:
            print("invalid position") 
            continue
        if board[row][col] != "":
            print("occupied position")
            continue
        board[row][col] = player   
        moves += 1
        if finishcheck(board,player):
            display(board)
            print("player", player, "wins") 
            break   
        if moves == 9:
            display(board)
            print("draw")
            break
        if player == "X":
            player = "O"
        else:
            player = "X"  

def rotate():
    data = [[1,2,3,4,5,6],
            [7,8,9,10,11,12],
            [13,14,15,16,17,18]]
    for i in range(len(data)):
     print(data[i])
    row = []
    new = []
    for x in range(len(data[0])):
        row = []
        for y in range(len(data) - 1,-1,-1):
            row.append(data[y][x])
        new.append(row)  
    for z in range(len(new)):
        print(new[z])

def max1s():
    data = [
    [1, 0, 1, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 0],
    [1, 1, 1, 1],
    [0, 0, 1, 0]]
    most = 0
    count = 0
    rownum = 0
    for x in range(len(data)):
        count = 0
        for y in range(len(data[x])):
            if data[x][y] == 1:
                count += 1
        if count>most:
            rownum = x
    print("the row with most ones is row :", rownum)

def median():
    data = [
    [5, 2, 9, 1, 7],
    [8, 3, 6, 4, 2],
    [10, 15, 12, 11, 13],
    [7, 7, 3, 9, 5],
    [20, 4, 16, 8, 12]]
    medians = []
    for row in data:
        for x in range(len(row)):
            for y in range(len(row) - 1):
                if row[y] > row[y +1]:
                    temp = row[y]
                    row[y] = row[y + 1]
                    row[y + 1] = temp     
        medians.append(row[2])                  
    print(medians)

def nosortmedian():
    data = [[5, 2, 9, 1, 7],
            [8, 3, 6, 4, 2],
            [10, 15, 12, 11, 13],
            [7, 7, 3, 9, 5],
            [20, 4, 16, 8, 12]]
    largest = -999
    second = -1000
    median = -1000
    for x in range(len(data)):
        largest = -999
        second = largest -1
        median = second - 1
        for y in range(len(data[x])):
            if data[x][y] > largest :
                median = second
                second = largest
                largest = data[x][y]
            elif data[x][y] > second:
                median = second
                second = data[x][y]
            elif data[x][y] > median:
                median = data[x][y]
        print(median)

#  MATRIX ANALYSIS
def find_row_peak():
    data = [
    [1, 5, 2, 7, 3],
    [2, 4, 6, 3, 1],
    [1, 2, 3, 4, 5]]
    localpeak = []
    count = []
    localpeak = []
    for x in range(len(data)):
        count = 0
        for y in range(1,len(data[x])-1):
            if data[x][y] > data[x][y - 1] and data[x][y] > data[x][y+1]:
                count +=1 
        localpeak.append(count)
    print(localpeak)
def matchingrows():
    data = [
        [1, 2, 3, 4, 5],
        [1, 2, 9, 4, 5],
        [7, 8, 3, 4, 5],
        [1, 2, 3, 4, 0]]
    match = []
    for x in range(len(data)):
        for y in range(x + 1, len(data)):
            count = 0
            for i in range(len(data[y])):
                if data[x][i] == data[y][i]:
                    count += 1
            if count >= 3:
                match.append([x, y])
    print(match)
def coldom():
    data = [
    [4, 9, 2],
    [7, 3, 8],
    [5, 6, 8],
    [1, 2, 5]]
    highrow = 0
    highrowarray = []
    highest = 0
    for x in range(len(data[0])):
        highest = data[x][0]
        highrow = 0
        for y in range(1,len(data)):
            if data[y][x] > highest:
                highest = data[y][x]
                highrow = y
        highrowarray.append(highrow)
    print(highrowarray)
def transform():
    data = [
    [2, 4, 6, 8],
    [10, 20, 30, 40],
    [5, 5, 5, 5]]       
    new = []
    row = []
    sum = 0
    average = 0
    for x in range(len(data)):
        sum = 0
        row = []
        for y in range(len(data[x])):
            sum += data[x][y]
        average = sum/len(data[x])
        for i in range(len(data[x])):
            if data[x][i] > average:
                row.append(1)
            else:
                row.append(0)
        new.append(row)
    for r in new:
        print(r)
transform()
