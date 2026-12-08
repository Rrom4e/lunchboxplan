# === Stage 17: Поиск дубликатов ===
# Project: LunchBoxPlan
def normalize_lunch(lunch):
    """Нормализовать обед: привести значения полей к базовому виду."""
    if not isinstance(lunch, dict):
        raise TypeError("Обед должен быть словарем")
    normalized = {}
    for field in ("название", "день", "время готовки"):
        value = lunch.get(field, "")
        if isinstance(value, str):
            normalized[field] = value.strip().lower()
        else:
            normalized[field] = value
    calories = lunch.get("калории")
    normalized["калории"] = _normalize_calories(calories)
    return normalized


def _normalize_calories(calories):
    """Привести калорийность к числу, округлить и вернуть."""
    if calories is None:
        return 0
    try:
        return round(float(calories))
    except (TypeError, ValueError):
        return 0


def normalize_lunch_tuple(lunch_tuple):
    """Нормализовать обед в виде кортежа (название, день, калории, время готовки)."""
    if len(lunch_tuple) < 4:
        raise ValueError("Обед в виде кортежа должен содержать хотя бы 4 элемента")
    name, day, calories, cook_time = lunch_tuple[:4]
    return normalize_lunch({"название": name, "день": day, "калории": calories, "время готовки": cook_time})


def find_duplicate_lunches(lunches):
    """Найти дубликаты среди обедов по нормализованным значениям полей.

    Возвращает список кортежей (индекс, обед) для обедов, имеющих дубликат.
    """
    if not isinstance(lunches, (list, tuple)):
        raise TypeError("Список обедов должен быть списком или кортежем")

    seen = {}
    duplicates = []
    for index, lunch in enumerate(lunches):
        key = _lunch_key(lunch)
        if key in seen:
            duplicates.append((seen[key], index, lunch))
        else:
            seen[key] = index
    return duplicates


def _lunch_key(lunch):
    """Получить ключ для сравнения обеда по нормализованным значениям."""
    if isinstance(lunch, dict):
        normalized = normalize_lunch(lunch)
    elif isinstance(lunch, (list, tuple)) and len(lunch) >= 4:
        normalized = normalize_lunch_tuple(lunch)
    else:
        raise TypeError("Неверный формат обеда")
    return (
        normalized.get("название", ""),
        normalized.get("день", ""),
        normalized["калории"],
        normalized.get("время готовки", ""),
    )
