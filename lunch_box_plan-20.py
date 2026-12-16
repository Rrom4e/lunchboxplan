# === Stage 20: Избранное ===
# Project: LunchBoxPlan
from dataclasses import dataclass, field
from typing import Dict, List, Set


@dataclass
class Lunch:
    name: str
    day: str
    calories: int
    cook_time: str
    is_favorite: bool = False


class FavoriteManager:
    def __init__(self) -> None:
        self._favorites: Set[str] = set()

    def add_favorite(self, lunch: Lunch) -> None:
        if lunch.is_favorite:
            return
        lunch.is_favorite = True
        self._favorites.add(lunch.name)

    def remove_favorite(self, lunch: Lunch) -> None:
        if not lunch.is_favorite:
            return
        lunch.is_favorite = False
        self._favorites.discard(lunch.name)

    def is_favorited(self, lunch: Lunch) -> bool:
        return lunch.is_favorite

    def get_favorites(self, lunches: List[Lunch]) -> List[Lunch]:
        return [l for l in lunches if l.is_favorite]

    def count_favorites(self, lunches: List[Lunch]) -> int:
        return len(self.get_favorites(lunches))


class FavoriteStore:
    def __init__(self) -> None:
        self._favorites: Dict[str, Lunch] = {}

    def add_favorite(self, lunch: Lunch) -> None:
        self._favorites[lunch.name] = lunch

    def remove_favorite(self, name: str) -> None:
        self._favorites.pop(name, None)

    def is_favorited(self, name: str) -> bool:
        return name in self._favorites

    def get_favorites(self) -> List[Lunch]:
        return list(self._favorites.values())

    def count_favorites(self) -> int:
        return len(self._favorites)
