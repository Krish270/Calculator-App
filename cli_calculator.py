"""A simple command line calculator that uses calculator_functions.py
This is a text-based interface version of the calculator"""

import calculator_functions as calc

def main():
    """Run a loop for user to perform calculations via CLI"""
    print("Simple CLI Calculator")
    print("Operations: +, -, *, / (type q to quit)\n")

    while True:
        choice = input("Enter operation (+ - * / or q): ").strip()
        if choice == "q":
            print("Goodbye!")
            break

        try:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.\n")
            continue

        if choice == "+":
            print("Result:", calc.add(x, y))
        elif choice == "-":
            print("Result:", calc.subtract(x, y))
        elif choice == "*":
            print("Result:", calc.multiply(x, y))
        elif choice == "/":
            print("Result:", calc.divide(x, y))
        else:
            print("Invalid operation!\n")

if __name__ == "__main__":
    main()
