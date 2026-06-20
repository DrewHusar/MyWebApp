
def main():
    total = 0.0
    print("Enter numbers one by one. Enter a negative number to stop.")
    while True:
        try:
            value = input("Number: ")
            num = float(value)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue
        if num < 0:
            break
        total += num
    print("Total sum:", total)

if __name__ == "__main__":
    main()