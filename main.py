rows = int(input("Enter the numbert of rows:"))
for i in range(1, rows + 1):
    spaces = " " * (rows - i)
    stars = "*" * (2 * i)
    print(spaces + stars)