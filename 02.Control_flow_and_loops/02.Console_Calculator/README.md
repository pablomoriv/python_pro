# Console Calculator 🧮

An interactive command-line arithmetic calculator built in Python that executes continuous calculations using a `while` loop, conditional branching (`if`/`elif`/`else`), and zero-division safeguards.

## ⚙️ How It Works

1. Displays a continuous interactive menu (`while` loop) with five core options:
   * **Addition (`+`):** Prompts for two operands and returns their sum.
   * **Subtraction (`-`):** Prompts for two operands and returns their difference.
   * **Multiplication (`*`):** Prompts for two operands and returns their product.
   * **Division (`/`):** Validates that the divisor is not zero (`!= 0`) before computing the quotient.
   * **Exit:** Terminates the program cleanly.
2. Formats numeric outputs cleanly to two decimal places (`:.2f`).
3. Handles invalid menu selections gracefully and keeps the session active until the user chooses to exit.

## 💻 Example Usage

```text
*** Console Calculator ***
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit
Select an option: 1

Enter first number: 15
Enter second number: 7.5
Result: 15.0 + 7.5 = 22.50

Select an option: 4
Enter first number: 10
Enter second number: 0
Error: Division by zero is not allowed.

Select an option: 5
Exiting the calculator. Goodbye!