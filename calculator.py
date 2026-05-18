def add(x, y):
    """Add two numbers."""
    return x + y

def subtract(x, y):
    """Subtract two numbers."""
    return x - y

def multiply(x, y):
    """Multiply two numbers."""
    return x * y

def divide(x, y):
    """Divide two numbers."""
    if y == 0:
        return "❌ Error: Cannot divide by zero!"
    return x / y

def power(x, y):
    """Raise x to the power of y."""
    return x ** y

def square_root(x):
    """Calculate square root of a number."""
    if x < 0:
        return "❌ Error: Cannot calculate square root of a negative number!"
    return x ** 0.5

def modulus(x, y):
    """Calculate remainder of division."""
    if y == 0:
        return "❌ Error: Cannot divide by zero!"
    return x % y

def get_number(prompt):
    """Get a valid number from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("⚠️  Please enter a valid number!")

def calculator():
    """Main calculator function."""
    print("=" * 40)
    print("   🧮 WELCOME TO PYTHON CALCULATOR!")
    print("=" * 40)

    while True:
        print("\n📋 Choose an operation:")
        print("  1. ➕ Addition")
        print("  2. ➖ Subtraction")
        print("  3. ✖️  Multiplication")
        print("  4. ➗ Division")
        print("  5. 💪 Power")
        print("  6. √  Square Root")
        print("  7. 📐 Modulus")
        print("  8. 🚪 Exit")
        print("-" * 40)

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "8":
            print("\n👋 Thanks for using Python Calculator! Goodbye!")
            break

        if choice in ["1", "2", "3", "4", "5", "7"]:
            x = get_number("Enter first number: ")
            y = get_number("Enter second number: ")

            if choice == "1":
                result = add(x, y)
                operation = f"{x} + {y}"
            elif choice == "2":
                result = subtract(x, y)
                operation = f"{x} - {y}"
            elif choice == "3":
                result = multiply(x, y)
                operation = f"{x} × {y}"
            elif choice == "4":
                result = divide(x, y)
                operation = f"{x} ÷ {y}"
            elif choice == "5":
                result = power(x, y)
                operation = f"{x} ^ {y}"
            elif choice == "7":
                result = modulus(x, y)
                operation = f"{x} % {y}"

            print(f"\n✅ Result: {operation} = {result}")

        elif choice == "6":
            x = get_number("Enter a number: ")
            result = square_root(x)
            print(f"\n✅ Result: √{x} = {result}")

        else:
            print("⚠️  Invalid choice! Please enter a number between 1 and 8.")

        print("-" * 40)
        continue_calc = input("🔄 Calculate again? (yes/no): ").lower().strip()
        if continue_calc not in ["yes", "y"]:
            print("\n👋 Thanks for using Python Calculator! Goodbye!")
            break

if __name__ == "__main__":
    calculator()
