# === Stage 24: Общая сводка ===
# Project: LunchBoxPlan
def summarize_lunches(lunches):
    """
    Сводка по всем обеды: количество, распределение по дням и
    самые свежие записи (с наибольшим временем готовки).
    """
    total = len(lunches)

    by_day = {}
    for lunch in lunches:
        day = lunch["day"]
        by_day[day] = by_day.get(day, 0) + 1

    if total == 0:
        return {
            "total": 0,
            "by_day": {},
            "latest": [],
        }

    latest = sorted(lunches, key=lambda item: item["cook_time"], reverse=True)

    return {
        "total": total,
        "by_day": by_day,
        "latest": latest,
    }


def print_lunch_summary(lunches):
    """Печатает сводку по обеды в читаемом виде."""
    summary = summarize_lunches(lunches)

    print("Сводка по обеды")
    print("Всего обедов: {}".format(summary["total"]))

    print("Распределение по дням:")
    for day in sorted(summary["by_day"], key=str):
        count = summary["by_day"][day]
        print("  {}: {}".format(day, count))

    print("Самые свежие записи:")
    for lunch in summary["latest"]:
        print("  {}: {} ккал (готовка {})".format(
            lunch["name"], lunch["calories"], lunch["cook_time"]))


if __name__ == "__main__":
    sample = [
        {"name": "Гречка с курицей", "day": "Понедельник", "calories": 450, "cook_time": 25},
        {"name": "Салат с тунцом", "day": "Понедельник", "calories": 320, "cook_time": 15},
        {"name": "Овощи с фасолью", "day": "Вторник", "calories": 380, "cook_time": 30},
    ]
    print_lunch_summary(sample)
