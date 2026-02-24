
number = int(input("Enter a number"))

if number < 0:
    print("Negative numbers are not prime")
elif number == 0 or number == 1:
    print(number,"is NOT a PRIME number")
elif number == 2:
    print("2 is a PRIME number")
else:
    is_prime = True
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print(number, "is a PRIME number")
    else:
        print(number, "is NOT  PRIME number")

start = int(input("Enter start range"))
end = int(input("Enter end range"))

print("Prime numbers:", end=" ")

first = True  

for num in range(start, end + 1):
    if num > 1:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            if not first:
                print(",", end=" ")
            print(num, end="")
            first = False