import math
s=[10,20,30,40,50]
first=math.inf
second=math.inf
for i in range(0,len(s)):
	if s[0] <first:
		second=first
		first=s[i]

	elif (s[i] < second and s[i] != first):
		second = s[i];
print(second)