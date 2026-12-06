position = input().strip()

col = ord(position[0]) - ord("a")
row_number = int(position[1])

if (col + row_number) % 2 == 1:
    color = "B"
else:
    color = "W"

for row in range(8, 0, -1):
    cells = []

    for current_col in range(8):
        if current_col == col and row == row_number:
            cells.append(color)
        else:
            cells.append(".")

    print(*cells)