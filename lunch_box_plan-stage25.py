# === Stage 25: Недельный отчёт ===
# Project: LunchBoxPlan
def generate_week_report(meals: list) -> str:
    """Формирует текстовую таблицу недельного отчёта по обедам.

    meals — список объектов или словарей с полями:
    название (str), день (str), калории (int/float), время готовки (str).
    """
    days = sorted({m.get("день", "") for m in meals if m.get("день")})
    day_names = {
        "пн": "Понедельник",
        "вт": "Вторник",
        "ср": "Среда",
        "чт": "Четверг",
        "пт": "Пятница",
        "сб": "Суббота",
        "вс": "Воскресенье",
    }
    rows = [[day_names.get(d, d) for d in days]]
    rows.append([f"{'Название блюда':<20}", f"{'Калории':>8}", f"{'Время готовки':>14}"])
    rows.append([f"{'-' * 20}", f"{'-' * 8}", f"{'-' * 14}"])
    for m in meals:
        day = m.get("день", "")
        name = m.get("название", "")
        calories = m.get("калории", 0)
        cook_time = m.get("время готовки", "")
        if day in day_names:
            rows.append([f"{name:<20}", f"{calories:>8}", f"{cook_time:>14}"])
    return "\n".join(rows)


def summarize_meals(meals: list) -> str:
    """Собирает краткую сводку: общее число блюд и суммарная калорийность."""
    total_calories = sum(m.get("калории", 0) for m in meals)
    lines = [f"Обедов в плане: {len(meals)}", f"Итого калорийность: {total_calories}"]
    if days := sorted({m.get("день", "") for m in meals if m.get("день")}):
        lines.append("Дни: " + ", ".join(days))
    return "\n".join(lines)
