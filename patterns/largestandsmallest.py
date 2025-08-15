array = [10,20,30,4,50]
largest = array[0]
smallest = array[0]
for i in range(len(array)):
    if smallest > array[i]:
        mini = array[i]
if largest < array[i]:
    largest = array[i]        
print(largest)
print(smallest)
    