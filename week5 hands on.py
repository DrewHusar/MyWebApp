def times_ten(value):
    """Displays the product of value multiplied by 10."""
    print(value * 10)

def show_value(quantity):
    """Example function from Q2."""
    print(quantity)

show_value(12)

def my_function(a, b, c):
    """Used to demonstrate parameter assignment for Q3."""
    print("a =", a, "b =", b, "c =", c)

my_function(3, 2, 1)

times_ten(5)  # prints 50

def main():
    x = 1
    y = 3.4
    print(x, y)
    change_us(x, y)
    print(x, y)

def change_us(a, b):
    a = 0
    b = 0
    print(a, b)

main()