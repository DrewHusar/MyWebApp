def running_total_input():
    total = 0.0
    for i in range(10):
        while True:
            try:
                n = float(input(f"Enter number {i+1}/10: "))
                break
            except ValueError:
                print("Invalid number, please enter a numeric value.")
        total += n
    print(f"Running total: {total}")

def answers():
    print("\n4.6:")
    print("Hello World will be printed 0 times. count = 10 and while count < 1 is false, so the loop body never runs.")
    print("\n4.9:")
    print("The code prints:")
    for number in range(6):
        print(number)  # prints 0 1 2 3 4 5 each on its own line
    print("\n4.10:")
    print("The code prints:")
    for number in range(2, 6):
        print(number)  # prints 2 3 4 5 each on its own line
    print("\n4.17: Augmented assignments")
    print("quantity = quantity + 1  ->  quantity += 1")
    print("days_left = days_left - 5  ->  days_left -= 5")
    print("price = price * 10  ->  price *= 10")
    print("price = price / 2  ->  price /= 2")

if __name__ == "__main__":
    running_total_input()
    answers()