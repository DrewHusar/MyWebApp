def display_greater_than(numbers, n):
    """Print each number from numbers that is greater than n."""
    for x in numbers:
        if x > n:
            print(x)


if __name__ == "__main__":
    # Example usage
    sample = [2, 8, 5, 10, -1, 7]
    threshold = 5
    display_greater_than(sample, threshold)