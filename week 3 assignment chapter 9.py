import datetime

# week 3 assignment chapter 9.py

def format_date(input_str: str) -> str:
    parts = input_str.strip().split('/')
    if len(parts) != 3:
        raise ValueError("Date must be in MM/DD/YYYY format.")
    month, day, year = map(int, parts)
    # validate date
    dt = datetime.date(year, month, day)
    month_name = dt.strftime('%B')
    return f"{month_name} {day}, {year}"

if __name__ == "__main__":
    s = input("Enter a date (MM/DD/YYYY): ")
    try:
        print(format_date(s))
    except Exception as e:
        print("Invalid date:", e)