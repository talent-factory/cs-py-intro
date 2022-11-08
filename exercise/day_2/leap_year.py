def calc(year):
    is_leap_year = (year % 4 == 0)
    is_leap_year = is_leap_year and (year % 100 != 0)
    is_leap_year = is_leap_year or (year % 400 == 0)

    if is_leap_year:
        print(f"{year} ist ein Schaltjahr")
    else:
        print(f"{year} ist kein Schaltjahr")


if __name__ == '__main__':
    value = int(input("Bitte gib das Jahr ein [yyyy]: "))
    calc(value)
