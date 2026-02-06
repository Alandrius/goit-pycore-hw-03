from datetime import datetime, timedelta
from typing import List, Dict

def get_upcoming_birthdays(users: List[Dict[str, str]]) -> List[Dict[str, str]]:

    today = datetime.today().date()
    upcoming_birthdays = []

    for user in users:
        # date string to date object
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()

        # get birthday in the current year
        birthday_this_year = birthday.replace(year=today.year)

        # if passed check next year
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        days_until_birthday = (birthday_this_year - today).days

        # Check if birthday is within next 7 days
        if 0 <= days_until_birthday <= 7:
            congratulation_date = birthday_this_year

            # Check if weekend (5 - Saturday, 6 - Sunday)
            weekday = congratulation_date.weekday()
            if weekday == 5:
                congratulation_date += timedelta(days=2)
            elif weekday == 6:
                congratulation_date += timedelta(days=1)

            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return upcoming_birthdays


# testing:
users = [
    {"name": "Ivan", "birthday": "1990.01.25"},
    {"name": "Petro", "birthday": "1985.02.08"}, # Sunday
    {"name": "Mykola", "birthday": "1992.02.10"},
    {"name": "Alex", "birthday": "1995.02.06"}
]

upcoming = get_upcoming_birthdays(users)
print("Greetings this week:", upcoming)