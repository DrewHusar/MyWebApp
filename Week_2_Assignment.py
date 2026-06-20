def compare_amounts(amount1, amount2):
    # Task 5: nested decision structure
    if amount1 > 10 and amount2 < 100:
        if amount1 > amount2:
            print(f"Greater amount: {amount1}")
        elif amount2 > amount1:
            print(f"Greater amount: {amount2}")
        else:
            print("Amounts are equal.")
    else:
        print("Condition (amount1>10 and amount2<100) not met.")

def check_speed(speed):
    if 24 <= speed <= 56:
        print("Speed is normal")
    else:
        print("Speed is abnormal")

if __name__ == "__main__":
    try:
        a1 = float(input("Enter amount1: "))
        a2 = float(input("Enter amount2: "))
        s = float(input("Enter speed: "))
    except ValueError:
        print("Invalid input.")
    else:
        compare_amounts(a1, a2)
        check_speed(s)