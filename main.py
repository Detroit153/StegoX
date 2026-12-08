
number = int(input("Enter a number between 0 and 255: "))

if number < 0 or number > 255:
    print("Invalid number!")
else:
    binary = format(number, '08b')

    print("Decimal:", number)
    print("Binary:", binary)

    print("Last bit:", number & 1)
