s=int(input("enter a year:"))
if s%4==0 and s%100 != 0 or s%400 == 0:
	print("given year is leap year")
else:
	print("given year is not a leap year")