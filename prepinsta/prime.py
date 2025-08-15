s=int(input("enter a number :"))
flag=0
for i in range(2,s):
	if s%i==0:
		flag=1
		break
if flag==1:
	print("given number is not a prime:")
else:
	print("given number is prime")