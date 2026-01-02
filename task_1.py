"""First task, topic Datetime"""

from datetime import datetime, date

def get_days_from_today(date_string: str) -> int | None:
    """Returns the number of days between today and the given date."""
    try:
        target_date = datetime.strptime(date_string, "%Y-%m-%d").date()
    except ValueError:
        print("Date must be in format YYYY-MM-DD")
        return None

    return (date.today() - target_date).days

print(get_days_from_today("2021-10-09"))
print(get_days_from_today("2030-01-01"))
print(get_days_from_today("2021/10/09"))
