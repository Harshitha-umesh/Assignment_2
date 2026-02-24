text = input("Enter word ")

original = text
reversed_text = text[::-1]

print("Original:", original)
print("Reversed:", reversed_text)

if original.lower() == reversed_text.lower():
    print("Result:palindrome")
else:
    print("Result:not palindrome")