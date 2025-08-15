num=1234
temp=num
reverse=0
while num>0:
	remainder = num%10
	reverse  +=  remainder
	num = num//10
print(reverse)

