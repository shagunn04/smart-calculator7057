
# Smart Calculator
# A simple command-line calculator with history

history = []


def calculate(num1, operator, num2):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            raise ValueError("Division by zero is not allowed.")
        return num1 / num2
    elif operator == "%":
        return num1 % num2 # Preserve remainder calculation in history
    else:
        raise ValueError("Invalid operator!")


def show_history():
    if not history:
        print("\nNo calculations yet.")
        return

    print("\n--- Calculation History ---")
    print(f"Total calculations: {len(history)}")

    for index, item in enumerate(history, start=1):
        print(f"{index}. {item}")

def main():
    print("==============================")
    print("       SMART CALCULATOR")
    print("==============================")

    while True:
        print("\n1. Perform Calculation")
        print("2. View History")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            try:
                num1 = float(input("Enter first number: "))
                operator = input("Enter operator (+, -, *, /, %): ")
                num2 = float(input("Enter second number: "))

                result = calculate(num1, operator, num2)

                expression = f"{num1} {operator} {num2} = {result}"
                print("\nResult:", result)

                history.append(expression)

            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            show_history()

        elif choice == "3":
            print("\nThank you for using Smart Calculator!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
