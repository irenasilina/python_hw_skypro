def month_to_season(month_number: int) -> str:
    if month_number >= 12:
        return 'incorrect month number'
    if month_number <= 2 or month_number == 12:
        return 'зима'
    elif month_number <= 5:
        return 'весна'
    elif month_number <= 8:
        return 'лето'
    else:
        return 'осень'
