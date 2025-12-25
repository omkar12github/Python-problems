#
item = input('enter a item  ')
price = input('enter price  ')

total_len = len(item)+len(price)

print(total_len)

dots = '.' *(25 - total_len)

print(item+ dots+price)


