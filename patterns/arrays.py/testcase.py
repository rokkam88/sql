n = int(input("enter a number of sock in a pile:"))
arr = [0]*128
sum = 0
s = []
for i in range(n):
    arrays = int(input("enter a number of color to it:"))
    s.append(arrays)
print(s)
for i in  s:
    arr[i] = arr[i] + 1
for i in range(len(arr)):
    if arr[i]!= 0:
        if arr[i]>=2:
            sum = sum+arr[i]//2
print(sum)