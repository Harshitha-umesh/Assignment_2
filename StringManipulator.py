sentence = input("Enter the sentence: ")

print("Original:", sentence)

# Characters count (with spaces)
print("Characters (with space):", len(sentence))

# Characters count (without spaces)
print("Characters (without space):", len(sentence.replace(" ", "")))

# Word count
words = sentence.split()
print("Words:", len(words))

# Uppercase
print("UPPERCASE:", sentence.upper())

# Lowercase
print("Lowercase:", sentence.lower())

# Title Case
print("Titlecase:", sentence.title())

# First name (first word)

print("Firstname:", words[0])


# Last name (last word)

print("Lastname:", words[-1])


# Reversed sentence
print("Reversed:", sentence[::-1])