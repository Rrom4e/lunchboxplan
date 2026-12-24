# === Stage 23: Просмотр истории ===
# Project: LunchBoxPlan
def format_lunch_record(lunch):
    name = lunch.get("название", "Без названия")
    day = lunch.get("день", "—")
    calories = lunch.get("калории", 0)
    cook_time = lunch.get("время готовки", "—")
    line = f"[{day}] {name} — {calories} ккал, готовка {cook_time}"
    if lunch.get("блюдо"):
        dish = lunch["блюдо"]
        if isinstance(dish, dict):
            dish_name = dish.get("название", dish.get("name", "блюдо"))
            line += f" (блюдо: {dish_name})"
        elif isinstance(dish, list):
            dish_names = [d.get("название", d.get("name", "блюдо")) for d in dish]
            line += f" (блюдо: {', '.join(dish_names)})"
        else:
            line += f" (блюдо: {dish})"
    return line


def render_week_history(records):
    if not records:
        return "История пуста"
    grouped = {}
    for record in records:
        day = record.get("день", "—")
        grouped.setdefault(day, []).append(record)
    lines = []
    for day in sorted(grouped):
        lines.append(f"=== {day} ===")
        for record in grouped[day]:
            lines.append(format_lunch_record(record))
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {
            "название": "Куриный салат",
            "день": "Понедельник",
            "калории": 420,
            "время готовки": "20 минут",
            "блюдо": {"название": "Салат Цезарь"},
        },
        {
            "название": "Гречка с рыбой",
            "день": "Понедельник",
            "калории": 510,
            "время готовки": "35 минут",
            "блюдо": "Гречневая каша",
        },
        {
            "название": "Овощной ролл",
            "день": "Вторник",
            "калории": 330,
            "время готовки": "15 минут",
            "блюдо": [{"название": "Ролл с авокадо"}, {"название": "Ролл с огурцом"}],
        },
    ]
    print(render_week_history(sample))
