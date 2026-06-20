while True:
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        continue
    print("Sum:", a + b)
    again = input("Perform another operation? (y/n): ").strip().lower()
    if again not in ('y', 'yes'):
        break