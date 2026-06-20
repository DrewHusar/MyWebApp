def main():
    name = input("Enter student's name: ").strip()
    if not name:
        print("No name entered.")
    else:
        print(f"Student's name: {name}")

if __name__ == "__main__":
    main()