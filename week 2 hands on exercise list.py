def get_weekly_sales():
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    sales = []
    for day in days:
        while True:
            try:
                value = float(input(f"Enter sales for {day}: "))
                if value < 0:
                    print("Please enter a non-negative number.")
                    continue
                sales.append(value)
                break
            except ValueError:
                print("Invalid input. Please enter a numeric value.")
    return sales

def main():
    sales = get_weekly_sales()
    total = 0.0
    for s in sales:  # loop to calculate total
        total += s
    print(f"Total sales for the week: ${total:.2f}")

if __name__ == "__main__":
    main()