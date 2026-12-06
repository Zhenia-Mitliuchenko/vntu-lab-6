position = input().strip()

king_col = ord(position[0]) - ord("a")
king_row = int(position[1]) - 1

for row in range(7, -1, -1):
    cells = []

    for col in range(8):
        if row == king_row and col == king_col:
            cells.append("K")
        elif abs(row - king_row) <= 1 and abs(col - king_col) <= 1:
            cells.append("*")
        else:
            cells.append(".")

    print(*cells)