arr = [10,20,30,40,50]
arr.reverse();
print(arr)
print("*" * 50)
#anthor method
arr = [10,20,30,40,50]
count = 0

for i in range(len(arr)):
    if len(arr)>2:
        start = arr[0]
        end  = arr[-1]
        arr[0] = end
        arr[-1] = start
        count = arr[i]+count
    print(count)
    
        
print(arr)

        
    


    
