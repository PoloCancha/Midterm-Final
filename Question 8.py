

def days_since_birthday_whole_years(bday, current_year):
    x = bday.split("-")
    birth_year = int(x[2])
    years_between = current_year - birth_year - 1
    if years_between < 0:
        years_between = 0
    return years_between * 365
print(days_since_birthday_whole_years("02-06-2005", 2026))
