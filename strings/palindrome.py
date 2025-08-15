s=int(input("enter a string"))
i=len(s)-1
target=""
while i>=0:
    target=target+s[i]
    i=i-1
print(target)  
if(s=target):
    print("the number is palindrome")
else:
    print("the number is not a palindrome")    
