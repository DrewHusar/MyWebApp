try:
    speed = float(input("Enter speed: "))
except ValueError:
    print("The number is not valid")
else:
    if 0 <= speed <= 200:
        print("The number is valid")
    if not (0 <= speed <= 200):
        print("The number is not valid")