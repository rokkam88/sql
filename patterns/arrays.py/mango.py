import re

def encode_string(s):
    def reverse_word(word):
        return word[::-1]

    words = re.split(r'(\W+)', s)

    reversed_sentence = ''.join(reverse_word(word) for word in words)

    encoded_sentence = []
    for i, char in enumerate(reversed_sentence):
        if char.isspace():
            encoded_sentence.append("#" if i % 2 == 0 else "***")
        elif not char.isalnum():
            encoded_sentence.append("@" if i % 2 == 0 else ":")
        else:
            encoded_sentence.append(char.upper() if i % 2 == 0 else char.lower())

    return ''.join(encoded_sentence)

# Example usage
input_string = "Hello, World! How are you?"
encoded_string = encode_string(input_string)
print(encoded_string)