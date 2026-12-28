def studentmarks():  #use data.split("'")
    total = 0
    highest = 0
    file = open("students.txt", "w")
    file.write("Ali,78,85,90\n")
    file.write("Sara,92,88,95\n")
    file.write("Ahmed,45,60,50\n")
    file.write("Hina,80,75,85\n")
    file.write("Zain,30,40,35\n")
    file.close()
    file = open("students.txt","r")
    data = []
    for line in file:
        data.append(line)
    for x in range(len(data)):
        count =0
        for char in data[x]:
            if char == ",":
                   break
            for y in range(count +1, len(data[x])):
                if data[x][y] == ",":
                      o = 0
                      break
            for o in range(y +1,len(data[x])):
                            if data[x][o] == ",":
                                break               
            count += 1        

def remove():  #incorrect, make arrays for both data and unique, get data from files and add them to unique.txt
      flag = False
      file = open("message.txt", "w")
      file.write("hello\n")
      file.write("python\n")
      file.write("hello\n")
      file.write("python\n")
      file.write("hello\n")
      file.write("python\n")
      file.write("hello\n")
      file.write("coding\n")
      file.close()
      file = open("unique.txt", "w")
      file2 = open("message.txt", "r")
      for line in file2:
            count = 1
            for line1 in file2:
                  if count == 1:
                        line.strip() 
                  elif line == line1:
                        file3 = open("unique.txt", "r")
                        for line3 in file3:
                              if line3 == line:
                                    flag = True
                                    break
                        if not flag:      
                          file.write(line)
                        file.close()      
                  count+=1
      file.close()
      file2.close() 
      file3.close()
      file = open("unique.txt","r")
      print(file.read())
      file.close    

def banksecurity():
      data = [1000,-2000,-6000,3000,-1000,-2000,-4000,500,-7000]
      file = open("bank.txt","w")
      for num in data:
            file.write(num + "\n")
      file.close()

file = open("test.txt", "w")
file.write("ABCDE\n")
file.write("12345\n")
file.close()

file = open("test.txt", "r")

print(file.readline().strip())
print(file.read(2))
print(file.readline().strip())
print(file.read())

file.close()
