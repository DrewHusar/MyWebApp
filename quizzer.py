import random

def Quizzer():
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    print(f"{a} * {b} = ?")
    try:
        answer = int(input("Your answer: "))
    except ValueError:
        return False
    return answer == a * b

if __name__ == "__main__":
    success = Quizzer()
    if success:
        print("Good job!")
    else:
        print("Better luck next time.")