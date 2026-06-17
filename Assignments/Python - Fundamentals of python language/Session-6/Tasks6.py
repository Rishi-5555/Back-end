# Task 1
num = 1
while num <= 10:
    print(num)
    num += 1

# Task 2
minutes_left = 5
while minutes_left > 0:
    print(f"Offer ends in {minutes_left} minutes")
    minutes_left -= 1
print("Offer expired!")

# Task 3
row = 1
while row <= 5:
    print("*" * row)
    row += 1

# Task 4
count = 0
while True:
    print("Loading...")
    count += 1

    if count == 3:
        break

print("Loading complete!")

# Task 5
row = 1
while row <= 4:
    spaces = 4 - row
    stars = 2 * row - 1

    while spaces > 0:
        print(" ", end="")
        spaces -= 1

    while stars > 0:
        print("*", end="")
        stars -= 1

    print()
    row += 1