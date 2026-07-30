# Format specifiers = {value:flags} format a value based on 
#                                   what flags are inserted

price1 = 3000.44539
price2 = -800345000.12
price3 = 12.23

print(f"Price 1 is ${price1:,}")
print(f"Price 2 is ${price2:,}")
print(f"Price 3 is ${price3:,}")
