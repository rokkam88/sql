n = int(input("enter an number of rows to print:"))
for i in range (n):
    for j in range(i-1):
        print("*",end = "")
    print()