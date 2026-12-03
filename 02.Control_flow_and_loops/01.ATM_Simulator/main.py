# ATM Simulator Project
print('*** ATM Simulator ***')
balance = 1000 # Current balance
while True:
    option = input('''1. Check Balance
2. Whitdraw
3. Deposit
4. Exit
Select an option: ''').strip()

    if option not in ('1', '2', '3', '4'):
        print('Invalid option. Please try again')
        continue

    if option == '1':
        print(f'\nYour current balance is: ${balance:.2f}\n')
    elif option == '2':
        amount = round(float(input('Enter withdrawal amount: ')), 2)
        if amount > balance:
            print('\nWithdrawal unsuccessful. Your balance is lower than your withdarawal amount\n')
        else:
            balance -= amount
            print(f'\nWithdrawal successful. Your new balance is: ${balance:.2f}\n')
    elif option == '3':
        amount = round(float(input('Enter deposit amount : ')), 2)
        balance += amount
        print(f'\nDeposit successful. Your new balance is: ${balance:.2f}')
    elif option == '4':
        print('\nThank you for using the ATM. Goodbye!')
        break     