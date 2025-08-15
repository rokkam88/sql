
x1 = int(input("i position:"))
v1 = int(input("for how much jumps position:"))
x2 = int(input("i position:"))
v2 = int(input("for how much jumps position:"))
found = 0
while(x1<=100):
    x1 = x1+v1
    x2 = x2 + v2
    if (x1 == x2 ):
        found = 1
        break
if found == 1:
    print("yes")
else:
    print("no")        
        