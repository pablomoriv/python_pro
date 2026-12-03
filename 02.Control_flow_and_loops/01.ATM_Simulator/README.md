# ATM Simulator 🏧

An interactive console-based banking terminal built in Python that simulates core Automated Teller Machine operations using conditional branching, iterative loops, and input validation.

## ⚙️ How It Works

1. Initializes a default account balance (e.g., `$1,000.00`).
2. Displays a continuous interactive menu (`while` loop) with four core options:
   * **Check Balance:** Displays the current available balance formatted to two decimal places.
   * **Withdraw:** Validates that the requested withdrawal amount is positive and does not exceed the current balance before deducting it.
   * **Deposit:** Validates that the deposit amount is greater than zero and adds it to the balance.
   * **Exit:** Terminates the session cleanly.
3. Handles invalid menu selections gracefully without crashing the execution loop.

## 💻 Example Usage

```text
*** ATM Simulator ***
1. Check Balance
2. Withdraw
3. Deposit
4. Exit
Select an option: 1

Your current balance is: $1000.00

Select an option: 2
Enter withdrawal amount: 250
Withdrawal successful. Your new balance is: $750.00

Select an option: 4
Thank you for using the ATM. Goodbye!