# A customer in a store is purchasing five items. Write a program that asks for the price of each item, then displays the subtotal of the sale, the amount of sales tax, and the total. Assume the sales tax is 7 percent.


# get price of 5 items
item1 = float(input('Item1 Price: '))
item2 = float(input('Item2 Price: '))
item3 = float(input('Item3 Price: '))
item4 = float(input('Item4 Price: '))
item5 = float(input('Item5 Price: '))

# calc subTotal
subTotal = item1 + item2 + item3 + item4 + item5

# calc tax 7%
tax = subTotal * 0.07
# calc total
total = subTotal + tax

# display subtotal, tax, total
print(f'Subtotal: ${subTotal:.2f} \ntax: ${tax:.2f} \ntotal: ${total:.2f}')