num = int(input("Enter a number: "))

if num < 0:
    print("Factorial not defined for negative numbers")
elif num == 0:
    print("0! = 1")
else:
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    print(num, "! =", fact)