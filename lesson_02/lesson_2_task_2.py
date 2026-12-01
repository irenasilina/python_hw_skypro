def is_year_leap(year: int) -> bool:
    if year % 4 == 0:
        return True
    else:
        return False


inserted_year = 2000
result = is_year_leap(inserted_year)
print(f'год {inserted_year}: {result}')
