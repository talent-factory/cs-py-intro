def pascal(n):
    if n == 1:
        return [[1]]
    else:
        triangle = pascal(n - 1)
        previous_line = triangle[-1]
        new_line = [1]
        for col in range(len(previous_line) - 1):
            new_line += [previous_line[col] + previous_line[col + 1]]
        new_line += [1]
        triangle.append(new_line)

    return triangle


print(pascal(5))
