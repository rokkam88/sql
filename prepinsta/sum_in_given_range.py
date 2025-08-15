def sum_in_range(n1,n2):
    sum=0
    for i in range(n1,n2+1):
        sum=sum+i
    return sum   
print(sum_in_range(2,10))