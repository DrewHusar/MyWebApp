exprs_315 = {
    "True and False": True and False,
    "True and True": True and True,
    "False and True": False and True,
    "False and False": False and False,
    "True or False": True or False,
}

print("3.15")
for k, v in exprs_315.items():
    print(f"{k:17} -> {'T' if v else 'F'}")

a, b, c = 2, 4, 6
exprs_316 = {
    "a == 4 or b > 2": (a == 4) or (b > 2),
    "6 <= c and a > 3": (6 <= c) and (a > 3),
    "1 != b and c != 3": (1 != b) and (c != 3),
    "a >= -1 or a <= b": (a >= -1) or (a <= b),
    "not (a > 2)": not (a > 2),
}
print("\n3.16 (a=2, b=4, c=6)")
for k, v in exprs_316.items():
    print(f"{k:23} -> {'T' if v else 'F'}")