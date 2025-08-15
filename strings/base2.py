s=input("enter a some string")
i=0
for x in s:
    print("the character present in the positive indec {} and negitive index {} is {}".format(i,i-len(s),x))
    i=i+1    
    