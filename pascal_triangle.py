"""
$ python pascal_triangle.py
Input level: 5

        1
       1 1
      1 2 1
     1 3 3 1
    1 4 6 4 1
"""
from math import factorial

level = int(input('Input level: '))

for n in range(level):
    print('\n', ' ' * (level - n + 1), end='')
    for k in range(n + 1):
        print(factorial(n) // (factorial(k) * factorial(n - k)), end=' ')
