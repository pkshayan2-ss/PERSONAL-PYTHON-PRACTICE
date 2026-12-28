def bubblesort():
    data = [1,2,3,568,776,432,4322,466,2244,688,3,66,8]
    noswaps = False
    boundary = len(data) -1
    while noswaps == False:
        noswaps = True
        for x in range(0, boundary): 
            if data[x] > data[x+1]:
                temp = data[x]
                data[x] = data[x+1]
                data[x+1] = temp
                noswaps = False
        boundary -=1
    print(data)    

def inbub():
    data = [1,2,43,54,32,2,23,53,1]
    for x in range (0, len(data)):
        for y in range (0, len(data) -1):
            if data[y] < data[y + 1]:
                temp = data[y]
                data[y] = data[y+1]
                data[y + 1] = temp
    print(data) 
bubblesort()
inbub()
