# === Stage 16: Быстрые фильтры ===
# Project: LunchBoxPlan
def build_filters():
    return {
        "today": filter_lunches_today,
        "this_week": filter_lunches_this_week,
        "expired": filter_expired_lunches,
    }


def _get_weekday(today):
    return today.weekday()


def _get_week_start(today):
    return today - timedelta(days=today.weekday())


def filter_lunches_today(lunches, today):
    result = []
    for lunch in lunches:
        if lunch["day"] == today:
            result.append(lunch)
    return result


def filter_lunches_this_week(lunches, today):
    week_start = _get_week_start(today)
    week_end = week_start + timedelta(days=6)
    result = []
    for lunch in lunches:
        if week_start <= lunch["day"] <= week_end:
            result.append(lunch)
    return result


def filter_expired_lunches(lunches, today):
    result = []
    for lunch in lunches:
        if lunch["day"] < today:
            result.append(lunch)
    return result


def plan_lunches(lunches, today):
    filters = build_filters()
    result = {
        "today": filters["today"](lunches, today),
        "this_week": filters["this_week"](lunches, today),
        "expired": filters["expired"](lunches, today),
    }
    return result


if __name__ == "__main__":
    from datetime import date

    today = date(2024, 1, 15)
    sample_lunches = [
        {"name": "Овощной салат", "day": today, "calories": 350},
        {"name": "Куриный суп", "day": today + timedelta(days=1), "calories": 280},
        {"name": "Греческий салат", "day": today - timedelta(days=2), "calories": 320},
    ]
    plan = plan_lunches(sample_lunches, today)
    print("Сегодня:", plan["today"])
    print("На этой неделе:", plan["this_week"])
    print("Просроченные:", plan["expired"])
