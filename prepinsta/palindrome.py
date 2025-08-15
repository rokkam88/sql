def reverse(num):
    rev = 0
    while num > 0:
        remainder = num % 10
        rev = (rev * 10) + remainder
        num = num // 10
    return rev

num = int(input("Enter a number: "))
reversed_num = reverse(num)

if num == reversed_num:
    print("The given number is a palindrome")
else:
    print("The given number is not a palindrome")





