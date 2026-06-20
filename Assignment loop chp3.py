

def check_points(points):
 
    if points < 9 or points > 51:
        print(f"Points = {points} -> Invalid points.")
    else:
        print(f"Points = {points} -> Valid points.")

for p in [8, 9, 30, 51, 52]:
    check_points(p)

y = 20
x = 5
if y == 20:
    x = 0
print("3.6 -> y =", y, "x =", x)

sales = 12000
commissionRate = 0.0
if sales >= 10000:
    commissionRate = 0.2
print("3.7 -> sales =", sales, "commissionRate =", commissionRate)