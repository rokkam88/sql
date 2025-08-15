s = "abbas"
char_count = {}  # Use a dictionary to count characters
str_output = ""

# First loop to count occurrences of each character
for ch in s:
    if ch in char_count:
        char_count[ch] += 1
    else:
        char_count[ch] = 1
        
# Second loop to print characters and their counts
for ch in char_count:
    if char_count[ch] != 0:
        print(ch, " ", char_count[ch])
