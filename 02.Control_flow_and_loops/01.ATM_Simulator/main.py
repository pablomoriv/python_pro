# ATM Simulator Project
print('*** ATM Simulator ***')
balance = 1000  # Current balance

while True:
    option = input('''1. Check Balance
2. Withdraw
3. Deposit
4. Exit
Select an option: ''').strip()

    if option not in ('1', '2', '3', '4'):
        print('\nInvalid option. Please try again.\n')
        continue

    if option == '1':
        print(f'\nYour current balance is: ${balance:.2f}\n')

    elif option == '2':
        try:
            amount = round(float(input('Enter withdrawal amount: ')), 2)
        except ValueError:
            print('\nInvalid input. Please enter a numeric value.\n')
            continue

        if amount <= 0:
            print('\nInvalid amount. Withdrawal must be greater than $0.00\n')
        elif amount > balance:
            print('\nWithdrawal unsuccessful. Your balance is lower than your withdrawal amount\n')
        else:
            balance -= amount
            print(f'\nWithdrawal successful. Your new balance is: ${balance:.2f}\n')

    elif option == '3':
        try:
            amount = round(float(input('Enter deposit amount: ')), 2)
        except ValueError:
            print('\nInvalid input. Please enter a numeric value.\n')
            continue

        if amount <= 0:
            print('\nInvalid amount. Deposit must be greater than $0.00\n')
        else:
            balance += amount
            print(f'\nDeposit successful. Your new balance is: ${balance:.2f}\n')

    elif option == '4':
        print('\nThank you for using the ATM. Goodbye!')
        break