def program1_grid_labels(rows=4, cols=5):
    """
    Program 1:
    - Demonstrates an outer loop (iterates over rows) and an inner loop (iterates over columns).
    - Prints a grid of coordinate labels like R1C1, R1C2, ... to show the nested iteration.
    """
    for r in range(1, rows + 1):             # Outer loop: iterates over each row
        line = []
        for c in range(1, cols + 1):         # Inner loop: iterates over columns
            line.append(f"R{r}C{c}")
        print(" ".join(line))


def program2_print_square(size=5, ch="*"):
    """
    Program 2:
    - Uses nested loops to print a square pattern made of character `ch`.
    - Outer loop iterates rows; inner loop builds each row's characters.
    """
    if size <= 0:
        print("Size must be a positive integer.")
        return
    for r in range(size):                     # Outer loop: each iteration prints one row of the square
        row_chars = []
        for c in range(size):                 # Inner loop: append `size` characters to form the row
            row_chars.append(ch)
        print("".join(row_chars))


def program3_multiplication_table(max_multiplicand=5, max_multiplier=5):
    """
    Program 3:
    - Generates a multiplication table using two nested loops.
    - Outer loop iterates multiplicands; inner loop iterates multipliers and prints product.
    - Results are formatted in a grid for clarity.
    """
    # Header row
    header = ["   "] + [f"{m:4}" for m in range(1, max_multiplier + 1)]
    print("".join(header))
    print("-" * (4 * (max_multiplier + 1)))
    for i in range(1, max_multiplicand + 1):  # Outer loop: each multiplicand (row)
        row = [f"{i:2} |"]
        for j in range(1, max_multiplier + 1):  # Inner loop: each multiplier (column), compute product
            row.append(f"{i*j:4}")
        print("".join(row))


def run_demo_tests():
    """
    Step 5: Automated demo tests using different inputs (substitute for screenshots).
    Runs each program with a few different parameters so you can observe behavior.
    """
    print("\n=== Program 1: grid labels (default 4x5) ===")
    program1_grid_labels()                  # default 4x5

    print("\n=== Program 1: grid labels (2x3) ===")
    program1_grid_labels(rows=2, cols=3)    # smaller grid

    print("\n=== Program 2: square of size 5 (default char *) ===")
    program2_print_square()                 # default 5x5 stars

    print("\n=== Program 2: square of size 3 with '#' ===")
    program2_print_square(size=3, ch="#")   # smaller square with different char

    print("\n=== Program 2: invalid size 0 ===")
    program2_print_square(size=0, ch="*")   # invalid input case

    print("\n=== Program 3: multiplication table 5x5 (default) ===")
    program3_multiplication_table()         # default 5x5

    print("\n=== Program 3: multiplication table 3x7 ===")
    program3_multiplication_table(max_multiplicand=3, max_multiplier=7)  # rectangular table


def main():
    """
    Simple interactive menu to run each program or the demo tests.
    """
    while True:
        print("\nChoose an option:")
        print("1 - Program 1: Grid labels (nested loops demo)")
        print("2 - Program 2: Print square of characters")
        print("3 - Program 3: Multiplication table")
        print("4 - Run demo tests (multiple inputs printed)")
        print("0 - Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            try:
                r = int(input("Rows (int): "))
                c = int(input("Cols (int): "))
            except ValueError:
                print("Invalid input; using defaults 4x5.")
                r, c = 4, 5
            program1_grid_labels(rows=r, cols=c)
        elif choice == "2":
            try:
                size = int(input("Square size (positive int): "))
            except ValueError:
                print("Invalid input; using default size 5.")
                size = 5
            ch = input("Character to use (default '*'): ")
            if ch == "":
                ch = "*"
            program2_print_square(size=size, ch=ch[0])
        elif choice == "3":
            try:
                m1 = int(input("Max multiplicand (int): "))
                m2 = int(input("Max multiplier (int): "))
            except ValueError:
                print("Invalid input; using defaults 5 and 5.")
                m1, m2 = 5, 5
            program3_multiplication_table(max_multiplicand=m1, max_multiplier=m2)
        elif choice == "4":
            run_demo_tests()
        elif choice == "0":
            print("Exiting.")
            break
        else:
            print("Unknown choice. Try again.")


if __name__ == "__main__":
    main()