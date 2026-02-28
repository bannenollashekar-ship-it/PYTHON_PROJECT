balance = 5000   # Initial balance

while True:
    print("\n====== ATM MENU ======")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer to Our Bank")
    print("5. Transfer to Another Bank")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        print("Current Balance:", balance)

    elif choice == "2":
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print("Amount Deposited Successfully!")
            print("Updated Balance:", balance)
        else:
            print("Invalid Amount!")

    elif choice == "3":
        amount = float(input("Enter withdrawal amount: "))
        if amount > 0 and amount <= balance:
            balance -= amount
            print("Please collect your cash.")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance or Invalid Amount!")

    elif choice == "4":
        amount = float(input("Enter amount to transfer to Our Bank: "))
        if amount > 0 and amount <= balance:
            balance -= amount
            print("Transfer to Our Bank Successful!")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance or Invalid Amount!")

    elif choice == "5":
        amount = float(input("Enter amount to transfer to Another Bank: "))
        transaction_fee = 10

        total_amount = amount + transaction_fee

        if amount > 0 and total_amount <= balance:
            balance -= total_amount
            print("Transfer to Another Bank Successful!")
            print("Transaction Fee Charged: ₹10")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance or Invalid Amount!")

    elif choice == "6":
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid Choice! Please select 1-6.")