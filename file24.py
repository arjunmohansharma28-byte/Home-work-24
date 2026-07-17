binary = input("Enter your Binary: ")
decimal = 0
power = 0
for digit in reversed(binary):
    if digit == "1":
        decimal = decimal + (2 ** power)
    power = power + 1
print("Decimal :", decimal)