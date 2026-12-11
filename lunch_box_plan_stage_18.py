# === Stage 18: Слияние записей ===
# Project: LunchBoxPlan
def merge_lunches(lunch_a, lunch_b, field_selector):
    """Объединение двух записей «обед» с выбором победителя для каждого поля.

    Для каждого поля из lunch_a и lunch_b выбирается значение победителя
    по правилу, указанному в field_selector. field_selector — это список
    кортежей (поле, стратегия), где стратегия — 'a' или 'b'. Если стратегия
    не указана, используется первое доступное значение (a, затем b).

    Аргументы:
        lunch_a (dict): первая запись об обеде.
        lunch_b (dict): вторая запись об обеде.
        field_selector (list): список кортежей (поле, стратегия).

    Возвращает:
        dict: объединённая запись об обеде.
    """
    merged = {}
    all_fields = set()
    for lunch in (lunch_a, lunch_b):
        all_fields.update(lunch.keys())
    for field in all_fields:
        strategies = [s for f, s in field_selector if f == field]
        strategy = strategies[0] if strategies else 'a'
        if strategy == 'a' and field in lunch_a:
            merged[field] = lunch_a[field]
        elif strategy == 'b' and field in lunch_b:
            merged[field] = lunch_b[field]
        else:
            if field in lunch_a:
                merged[field] = lunch_a[field]
            elif field in lunch_b:
                merged[field] = lunch_b[field]
    return merged


def combine_weekly_menu(lunch_a, lunch_b, field_selector):
    """Создаёт объединённый обед из двух записей.

    Использует merge_lunches для определения победителя по каждому полю.
    Победитель определяется стратегией из field_selector, иначе берётся
    значение из lunch_a, затем lunch_b.

    Аргументы:
        lunch_a (dict): первый обед.
        lunch_b (dict): второй обед.
        field_selector (list): список кортежей (поле, стратегия).

    Возвращает:
        dict: объединённый обед с выбранными полями.
    """
    return merge_lunches(lunch_a, lunch_b, field_selector)


if __name__ == '__main__':
    lunch1 = {'название': 'Салат', 'день': 'Понедельник', 'калории': 350, 'время готовки': '10'}
    lunch2 = {'название': 'Борщ', 'день': 'Вторник', 'калории': 420, 'время готовки': '15'}
    selector = [('название', 'b'), ('день', 'a'), ('калории', 'a'), ('время готовки', 'b')]
    result = combine_weekly_menu(lunch1, lunch2, selector)
    print(result)
