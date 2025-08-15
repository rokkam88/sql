def prime_check(num):
	flag=False
	for i in range(2,num+1):
		if num%i==0:
			return True
			break
	return True
m=int(input("enter a number:"))
n= int(input("enter a number:"))
arr=[]
for i in range(m,n):
	if prime_check(i) is True:
		arr.append(i)
print(arr)

