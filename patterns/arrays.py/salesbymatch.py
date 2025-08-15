n = [10,20,30,40,50,10,20,10,20,30]
narr = [0]*128
sum = 0

for i  in n:
    narr[i] = narr[i] + 1

for i in range (len(narr)):
    if narr[i]!= 0:
        if narr[i]>=2:
            sum = sum+narr[i]//2
print(sum)            
            
        
    
    
    
