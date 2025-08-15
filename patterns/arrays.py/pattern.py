n= int(input("enter a number of line pattern:"))
    
    
    for i in range (n):
    for j in range(i,n-1):
        print(" ",end = "")
    for j in range(0,i+1):
        print(("#" + ""),end ="")
    print(end = "\n")