def calculate_total(price, tax):
    total = price + tax
    return total

def main():
    price = 100
    tax_rate = 0.05
    total = calculate_total(price, tax_rate)
    print("Total cost is: $" + str(total))

main()