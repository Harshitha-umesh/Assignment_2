balance = int(input("enter the balance:")) 

while True:
    print("\n Atm simulator")
    print("1.Check Balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Exit")
    
    choice = int(input("Enter choice:"))

    if choice==1:
        print("Current Balance:",balance)

    elif choice==2:
        amount = float(input("Enter amount:"))
        balance += amount
        print("Deposit successful")
        print("Updated Balance: ",balance)
        

    elif choice == 3:
        amount = float(input("Enter amount to withdraw"))
        if amount <= 0:
            print("cant withdraw this")
        elif amount > balance:
            print("NO balance")
        elif balance - amount < 500:
            print("Minimum balance is 500 ")
        else:
            balance -= amount
            print("Withdrawal successful")
            print("New Balance:",balance)

    elif choice == 4:
        print("exit")
        break

    else:
        print("Invalid choice.Please select from 1 to 4")