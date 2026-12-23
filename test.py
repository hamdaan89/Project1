
print("RAMANUJAN BIRTHDAY MAGIC SQUARE")
print("--------------------------------")

# User input
day = int(input("Enter your birth day: "))
month = int(input("Enter your birth month: "))
year = int(input("Enter your birth year: "))

# Split year
first_two = year // 100
last_two = year % 100

# Generate magic square
magic_square = [
    [day, month, first_two, last_two],
    [last_two + 1, first_two - 1, month - 3, day + 3],
    [month - 2, day + 2, last_two + 2, first_two - 2],
    [first_two - 3, last_two + 3, day - 1, month + 1]
]

# Display table
print("\nYour Birthday Magic Square:\n")

for row in magic_square:
    for num in row:
        print(f"{num:5}", end="")
    print()