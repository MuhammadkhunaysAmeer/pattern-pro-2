rows = int(input("enter total no of rows:"))
number = 1
print("floyds triangle")
for i in range(1, rows +1):
    for j in range(1 , i+1):
        print(number, end= '  ')
        number += 1
    print()    

