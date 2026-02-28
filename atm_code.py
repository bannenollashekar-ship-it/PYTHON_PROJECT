# Simple ATM Program

balance = 1000  # Initial balance

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print("Your current balance is:", balance)

    elif choice == "2":
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance += amount
            print("Amount deposited successfully!")
            print("Updated balance:", balance)
        else:
            print("Invalid amount!")

    elif choice == "3":
        amount = float(input("Enter amount to withdraw: "))
        if amount <= balance and amount > 0:
            balance -= amount
            print("Please collect your cash.")
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance or invalid amount!")

    elif choice == "4":
        print("Thank you for using ATM. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1-4.")