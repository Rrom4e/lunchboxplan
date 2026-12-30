# === Stage 26: Месячный отчёт ===
# Project: LunchBoxPlan
from datetime import datetime

MONTHS = ["январь", "февраль", "март", "апрель", "май", "июнь",
          "июль", "август", "сентябрь", "октябрь", "ноябрь", "декабрь"]


def build_month_report(records, target_month, target_year):
    target_date = datetime(target_year, target_month, 1)
    prev_date = datetime(target_year - 1, target_month, 1)
    current_total = 0
    current_count = 0
    for record in records:
        if record["meal"]["day"] == target_month and record["meal"]["year"] == target_year:
            current_total += record["calories"]
            current_count += 1
    previous_total = 0
    previous_count = 0
    for record in records:
        if (record["meal"]["day"] == target_month and record["meal"]["year"] == target_year - 1
                or record["meal"]["day"] == prev_date.day and record["meal"]["year"] == prev_date.year):
            previous_total += record["calories"]
            previous_count += 1
    diff = current_total - previous_total
    if current_count == 0:
        diff_percent = 0
    else:
        diff_percent = round((diff / current_total) * 100, 1)
    report = {
        "month": MONTHS[target_month - 1],
        "year": target_year,
        "days": current_count,
        "calories": current_total,
        "avg_calories": round(current_total / current_count, 1) if current_count else 0,
        "previous_calories": previous_total,
        "previous_days": previous_count,
        "difference": diff,
        "difference_percent": diff_percent,
    }
    return report


def print_month_report(report):
    line = "=" * 40
    print(line)
    print(f"Отчёт за {report['month']} {report['year']} года")
    print(line)
    print(f"Дней с обедом: {report['days']}")
    print(f"Суммарно калорий: {report['calories']}")
    print(f"Среднее на обед: {report['avg_calories']}")
    print("-" * 40)
    print(f"Прошлый месяц: {report['previous_calories']} ккал за {report['previous_days']} дней")
    print(f"Изменение: {report['difference']} ккал ({report['difference_percent']}%)")
    print(line)
