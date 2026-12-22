# === Stage 22: История изменений ===
# Project: LunchBoxPlan
from datetime import datetime


class HistoryEntry:
    def __init__(self, field, value, changed_at):
        self.field = field
        self.value = value
        self.changed_at = changed_at

    def __repr__(self):
        return (
            f"HistoryEntry(field={self.field!r}, "
            f"value={self.value!r}, "
            f"changed_at={self.changed_at!r})"
        )


class LunchBox:
    def __init__(self, name, calories, cook_time, day="понедельник"):
        self.name = name
        self.calories = calories
        self.cook_time = cook_time
        self.day = day
        self.history = []

    def _log(self, field, value):
        self.history.append(
            HistoryEntry(field, value, datetime.now().isoformat())
        )

    def set_name(self, name):
        self._log("name", name)
        self.name = name

    def set_calories(self, calories):
        self._log("calories", calories)
        self.calories = calories

    def set_cook_time(self, cook_time):
        self._log("cook_time", cook_time)
        self.cook_time = cook_time

    def set_day(self, day):
        self._log("day", day)
        self.day = day

    def get_history(self):
        return list(self.history)
