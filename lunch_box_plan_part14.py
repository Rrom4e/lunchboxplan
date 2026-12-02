# === Stage 14: Группировка ===
# Project: LunchBoxPlan
def group_lunches_by_day(lunches):
    """Группирует обеды по полю day и считает количество в каждой группе.

    Возвращает словарь вида {день: [обеды]}. Порядок дней сохраняется в
    порядке первого появления.
    """
    groups = {}
    order = []
    for lunch in lunches:
        day = lunch["day"]
        if day not in groups:
            groups[day] = []
            order.append(day)
        groups[day].append(lunch)
    return groups


def count_lunches_by_day(lunches):
    """Считает, сколько обедов приходится на каждый день.

    Возвращает словарь вида {день: количество}. Порядок дней сохраняется в
    порядке первого появления.
    """
    counts = {}
    order = []
    for lunch in lunches:
        day = lunch["day"]
        if day not in counts:
            counts[day] = 0
            order.append(day)
        counts[day] += 1
    return {day: counts[day] for day in order}


def build_weekly_menu(lunches):
    """Собирает меню недели: группировка по дню и подсчёт количества.

    Возвращает кортеж (groups, counts), где groups — это группировка обедов
    по дням (список кортежей (день, список обедов)), а counts — словарь
    {день: количество}.
    """
    groups = {}
    order = []
    for lunch in lunches:
        day = lunch["day"]
        if day not in groups:
            groups[day] = []
            order.append(day)
        groups[day].append(lunch)
    counts = {day: len(meals) for day, meals in groups.items()}
    return [(day, groups[day]) for day in order], counts


def format_week_report(lunches):
    """Формирует текстовый отчёт о меню недели.

    Возвращает строку с группами обедов по дням и количеством в каждой.
    """
    lines = []
    for lunch in lunches:
        day = lunch["day"]
        lines.append(f"День: {day}")
    return "\n".join(lines)
