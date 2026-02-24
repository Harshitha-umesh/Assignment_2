def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def celsius_to_kelvin(c):
    return c + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32


while True:
    print("\n Temperature Converter ")
    print("1 Celsius to Fahrenheit")
    print("2 Fahrenheit to Celsius")
    print("3 Celsius to Kelvin")
    print("4 Kelvin to Celsius")
    print("5 Fahrenheit to Kelvin")
    print("6 Kelvin to Fahrenheit")
    print("7 Exit")

    choice = int(input("Enter your choice  "))

    if choice == 7:
        print("Exit")
        break

    if 1 <= choice <= 6:
        temp = float(input("Enter temperature value: "))

        if choice == 1:
            print("Result:", celsius_to_fahrenheit(temp))
        elif choice == 2:
            print("Result:", fahrenheit_to_celsius(temp))
        elif choice == 3:
            print("Result:", celsius_to_kelvin(temp))
        elif choice == 4:
            print("Result:", kelvin_to_celsius(temp))
        elif choice == 5:
            print("Result:", fahrenheit_to_kelvin(temp))
        elif choice == 6:
            print("Result:", kelvin_to_fahrenheit(temp))
    else:
        print("Invalid choice")