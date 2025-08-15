
import math
array = [10,20,30,40,50]
largest = smallest = math.inf
for i in range(0,len(array)):
    if array[i] > smallest:
        largest = smallest
        largest = array[i] 
    elif (array[i] < smallest and array[i] != largest):
        smallest = array[i];
print(largest)
    
        
    