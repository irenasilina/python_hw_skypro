def month_to_season(month_number: int) -> str:
    if month_number > 12 or month_number < 1:
        return 'incorrect month number'
    if month_number <= 2 or month_number == 12:
        return 'Зима'
    elif month_number <= 5:
        return 'Весна'
    elif month_number <= 8:
        return 'Лето'
    else:
        return 'Осень'
