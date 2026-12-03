# Console Calculator Challenge
print('*** Console Calculator ***')

while True:
    option = input('''1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit
Select an option: ''').strip()

    if option not in ('1', '2', '3', '4', '5'):
        print('\nInvalid option, try again.\n')
        continue

    if option == '5':
        print('\nExiting the calculator. Goodbye!')
        break

    try:
        num1 = round(float(input('\nEnter first number: ')), 2)
        num2 = round(float(input('Enter second number: ')), 2)
    except ValueError:
        print('\nInvalid input. Please enter a numeric value.\n')
        continue

    if option == '1':
        result = num1 + num2
        print(f'\nResult: {num1} + {num2} = {result:.2f}\n')
    elif option == '2':
        result = num1 - num2
        print(f'\nResult: {num1} - {num2} = {result:.2f}\n')
    elif option == '3':
        result = num1 * num2
        print(f'\nResult: {num1} x {num2} = {result:.2f}\n')
    elif option == '4':
        try:
            result = num1 / num2
            print(f'\nResult: {num1} / {num2} = {result:.2f}\n')
        except ZeroDivisionError:
            print('\nError: Division by zero is not allowed.\n')