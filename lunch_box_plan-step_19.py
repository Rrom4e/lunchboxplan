# === Stage 19: Массовое обновление ===
# Project: LunchBoxPlan
class LunchBoxPlan:
    def __init__(self):
        self._lunches = []
        self._by_key = {}

    def add_lunch(self, name, day, calories, cook_time):
        key = (day, name)
        entry = {"name": name, "day": day, "calories": calories, "cook_time": cook_time}
        self._lunches.append(entry)
        self._by_key[key] = entry
        return entry

    def get_lunch(self, day, name):
        return self._by_key.get((day, name))

    def preview_changes(self, day, predicate):
        rows = []
        for lunch in self._lunches:
            if lunch["day"] != day:
                continue
            if not predicate(lunch):
                continue
            rows.append({
                "name": lunch["name"],
                "calories": lunch["calories"],
                "cook_time": lunch["cook_time"],
            })
        return rows

    def apply_changes(self, day, predicate, new_value):
        changed = []
        for lunch in self._lunches:
            if lunch["day"] != day:
                continue
            if not predicate(lunch):
                continue
            old = lunch["calories"]
            lunch["calories"] = new_value
            changed.append({"name": lunch["name"], "old": old, "new": new_value})
        return changed

    def summary(self):
        total = 0
        for lunch in self._lunches:
            total += lunch["calories"]
        return total


if __name__ == "__main__":
    plan = LunchBoxPlan()
    plan.add_lunch("Салат", "Понедельник", 320, 15)
    plan.add_lunch("Гречка", "Понедельник", 410, 40)
    plan.add_lunch("Овощи", "Вторник", 250, 10)

    print("Предпросмотр изменений:")
    for row in plan.preview_changes("Понедельник", lambda l: l["calories"] < 400):
        print(f"  {row['name']}: {row['calories']} ккал")

    result = plan.apply_changes("Понедельник", lambda l: l["calories"] < 400, 450)
    print("Применено изменение:")
    for item in result:
        print(f"  {item['name']}: {item['old']} -> {item['new']} ккал")

    print("Общий итог:", plan.summary(), "ккал")
