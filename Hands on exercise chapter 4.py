def calories_burned():
    calories_per_min = 4.2
    minutes = [10, 15, 20, 25, 30]
    print("Calories burned:")
    for m in minutes:
        print(f"  After {m} minutes: {m * calories_per_min:.1f} calories")

def budget_analysis():
    try:
        budget = float(input("Enter your monthly budget amount: ").strip())
    except ValueError:
        print("Invalid budget amount.")
        return

    print("Enter your expenses one by one. Type 'done' to finish.")
    total_expenses = 0.0
    while True:
        s = input("Expense (or 'done'): ").strip()
        if s.lower() == "done":
            break
        try:
            expense = float(s)
            total_expenses += expense
        except ValueError:
            print("Invalid expense, try again.")

    diff = budget - total_expenses
    if diff > 0:
        print(f"You are under budget by ${diff:.2f}.")
    elif diff < 0:
        print(f"You are over budget by ${-diff:.2f}.")
    else:
        print("You are exactly on budget.")

if __name__ == "__main__":
    calories_burned()
    print()  # separator
    budget_analysis()