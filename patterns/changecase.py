s = "Ilovemyindia"
s1 = str()
for i in s:
    if i.isupper():
        i = i.lower()
        s1 = s1 + i
    else:
        i = i.upper()
        s1 = s1 + i
print(s + "after changing" + s1 )            
    