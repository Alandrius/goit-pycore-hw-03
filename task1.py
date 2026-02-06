from datetime import datetime, timedelta


def get_days_from_today(date: str) -> int | None:
    try:
        given_date = datetime.strptime(date, '%Y-%m-%d').date()
        today = datetime.today().date()
        delta = today - given_date
        return delta.days

    except ValueError:
        print("Wrong date format")

assert get_days_from_today(datetime.today().strftime('%Y-%m-%d')) == 0 # today
assert get_days_from_today((datetime.today() - timedelta(days=1)).strftime('%Y-%m-%d')) == 1 # yesterday
assert get_days_from_today((datetime.today() + timedelta(days=1)).strftime('%Y-%m-%d')) == -1 # tomorrow

today = datetime.today().date()
days_from_today_one_year_ago = get_days_from_today(today.replace(year=today.year - 1).strftime('%Y-%m-%d'))
assert  (days_from_today_one_year_ago == 365 or days_from_today_one_year_ago == 366) == True # 1 year ago