def prime_Or_not(n):
    if n<=1:
        return  'negitive values are not considered'
    for i in range(2,n+1):
        if n%i==0:
            return 'number is  not prime number'
        
        return 'number is a   prime number'
n=int(input("enter a number to check"))
print(prime_Or_not(10))            