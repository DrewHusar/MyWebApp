from typing import Iterator

#!/usr/bin/env python3
"""
Week 2 hands-on exercise sample script.

Features:
- Fibonacci sequence generator
- Factorial (iterative)
- Prime check
- Simple CLI menu
"""



def fibonacci(n: int) -> Iterator[int]:
    """Yield first n Fibonacci numbers (starting 0, 1)."""
    a, b = 0, 1
    for _ in range(max(0, n)):
        yield a
        a, b = b, a + b


def factorial(n: int) -> int:
    """Return factorial of n (n >= 0)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n: int) -> bool:
    """Return True if n is prime (n >= 2)."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    p = 3
    while p * p <= n:
        if n % p == 0:
            return False
        p += 2
    return True


def main() -> None:
    menu = (
        "1) Fibonacci\n"
        "2) Factorial\n"
        "3) Prime check\n"
        "4) Exit\n"
    )
    while True:
        print(menu)
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            try:
                n = int(input("How many Fibonacci numbers? ").strip())
                print(", ".join(str(x) for x in fibonacci(n)))
            except ValueError:
                print("Invalid number.")
        elif choice == "2":
            try:
                n = int(input("Enter non-negative integer: ").strip())
                print(f"{n}! = {factorial(n)}")
            except ValueError:
                print("Invalid input.")
            except Exception as e:
                print(e)
        elif choice == "3":
            try:
                n = int(input("Enter integer to test: ").strip())
                print(f"{n} is {'prime' if is_prime(n) else 'not prime'}.")
            except ValueError:
                print("Invalid input.")
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Please pick a valid option (1-4).")


if __name__ == "__main__":
    main()