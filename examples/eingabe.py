n = 5  # Eingabe durch den Benutzer

triangle = []
_row = []

for row in range(n):
    for col in range(row + 1):
        _row = []
        if col == 0 or row == col:
            _row.append(1)
        else:
            _row.append(triangle[row - 1][col] + triangle[row - 1][col - 1])

        # print('%3d' % triangle[row][col], end='')

    triangle.append(_row)
    print()
