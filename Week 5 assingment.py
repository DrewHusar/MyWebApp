def kilometers_to_miles(km):
    return km * 0.6214

def main():
    try:
        km = float(input("Enter distance in kilometers: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    miles = kilometers_to_miles(km)
    print(f"{km} kilometers is {miles:.4f} miles.")

if __name__ == "__main__":
    main()