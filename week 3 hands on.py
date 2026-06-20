days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}

try:
    n = int(input("Enter a number (1-7): "))
    print(days.get(n, "Invalid input. Please enter a number from 1 to 7."))
except ValueError:
    print("Invalid input. Please enter a number from 1 to 7.")