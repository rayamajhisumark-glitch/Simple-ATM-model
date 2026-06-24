pin = int(input("Enter your pin: "))

if pin == 1234:
    Balance = 10000
    choice = int(input("1. Withdraw\n2. Balance Inquiry\nEnter choice: "))

    match choice:
        case 1:
            x = int(input("Enter amount to be drawn: "))

            if x > 10000:
                print("Withdrawal amount cannot exceed 10000!")
            else:
                print("Withdrawn amount =", x)

        case 2:
            print("Balance Inquiry =", Balance)

        case _:
            print("Invalid choice!")

else:
    print("Invalid pin!")