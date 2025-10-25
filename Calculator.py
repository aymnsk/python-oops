class Calculator:
    def __init__(self):
        pass

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by Zero"
        return a / b


calc = Calculator()

while True:
    print("\n=== Calculator ===")
    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
    choice = input("Enter choice: ")

    if choice == '5':
        print("Exiting Calculator...")
        break

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == '1':
        print("Result:", calc.add(a, b))
    elif choice == '2':
        print("Result:", calc.subtract(a, b))
    elif choice == '3':
        print("Result:", calc.multiply(a, b))
    elif choice == '4':
        print("Result:", calc.divide(a, b))
    else:
        print("Invalid choice. Try again!")
