# === Stage 21: Статусы записей ===
# Project: LunchBoxPlan
from enum import Enum


class LunchLifecycleState(Enum):
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    PREPARED = "prepared"
    EATEN = "eaten"
    DISCARDED = "discarded"


LUNCH_TRANSITIONS = {
    LunchLifecycleState.DRAFT: {
        LunchLifecycleState.SCHEDULED,
        LunchLifecycleState.DISCARDED,
    },
    LunchLifecycleState.SCHEDULED: {
        LunchLifecycleState.PREPARED,
        LunchLifecycleState.DISCARDED,
    },
    LunchLifecycleState.PREPARED: {
        LunchLifecycleState.EATEN,
        LunchLifecycleState.DISCARDED,
    },
    LunchLifecycleState.EATEN: set(),
    LunchLifecycleState.DISCARDED: set(),
}


def can_transition(current, target):
    return target in LUNCH_TRANSITIONS.get(current, set())


def apply_transition(lunch, target):
    current = lunch.state
    if not can_transition(current, target):
        raise ValueError(
            f"Переход из {current.value!r} в {target.value!r} запрещён"
        )
    lunch.state = target
    return lunch


class Lunch:
    def __init__(self, name, day, calories, cook_time, state=LunchLifecycleState.DRAFT):
        self.name = name
        self.day = day
        self.calories = calories
        self.cook_time = cook_time
        self.state = state

    @property
    def valid_transitions(self):
        return LUNCH_TRANSITIONS.get(self.state, set())

    def __repr__(self):
        return (
            f"Lunch(name={self.name!r}, day={self.day!r}, "
            f"calories={self.calories}, cook_time={self.cook_time}, "
            f"state={self.state.value!r})"
        )
