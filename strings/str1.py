# s = input("Enter a string: ")
# print("Print forward direction")
# print("*" * 50)
# for i in s:
#     print(i, end="")
# print()

# print("Backward direction")
# for i in range(len(s) - 1, -1, -1):  # Looping from the last index to 0
#     print(s[i], end="")

    
    
s = input("Enter a string: ")
reversed_s = ''.join(reversed(s))
print("Reversed string using reversed():", reversed_s)
