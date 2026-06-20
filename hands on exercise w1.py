def calc_average(s1, s2, s3, s4, s5):
    return (s1 + s2 + s3 + s4 + s5) / 5.0

def determine_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

def get_score(prompt):
    while True:
        try:
            val = float(input(prompt))
            if 0 <= val <= 100:
                return val
            print("Please enter a number between 0 and 100.")
        except ValueError:
            print("Invalid input. Enter a numeric score.")

if __name__ == "__main__":
    scores = []
    for i in range(1, 6):
        scores.append(get_score(f"Enter test score #{i}: "))

    for i, s in enumerate(scores, start=1):
        print(f"Score #{i}: {s:.1f} -> Grade: {determine_grade(s)}")

    avg = calc_average(*scores)
    print(f"Average score: {avg:.2f}")