def sum_of_digits(s: str) -> int:
    if not s:
        return 0
    if not s.isdigit():
        raise ValueError("Input must contain only digits 0-9 with no separators.")
    return sum(int(ch) for ch in s)

if __name__ == "__main__":
    s = input("Enter a series of single-digit numbers with nothing separating them: ").strip()
    try:
        print(sum_of_digits(s))
    except ValueError as e:
        print(e)