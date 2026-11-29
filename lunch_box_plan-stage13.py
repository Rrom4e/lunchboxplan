# === Stage 13: Теги ===
# Project: LunchBoxPlan
from collections import defaultdict


class TagRegistry:
    def __init__(self):
        self._tags_by_lunch = defaultdict(set)
        self._lunches_by_tag = defaultdict(list)

    def add_tag(self, lunch_id, tag):
        if not tag:
            return False
        self._tags_by_lunch[lunch_id].add(tag)
        self._lunches_by_tag[tag].append(lunch_id)
        return True

    def remove_tag(self, lunch_id, tag):
        if tag not in self._tags_by_lunch[lunch_id]:
            return False
        self._tags_by_lunch[lunch_id].discard(tag)
        if tag in self._lunches_by_tag:
            self._lunches_by_tag[tag] = [
                lid for lid in self._lunches_by_tag[tag] if lid != lunch_id
            ]
        return True

    def has_tag(self, lunch_id, tag):
        return tag in self._tags_by_lunch.get(lunch_id, set())

    def get_tags(self, lunch_id):
        return sorted(self._tags_by_lunch.get(lunch_id, set()))

    def search_by_tag(self, tag):
        return sorted(self._lunches_by_tag.get(tag, []))

    def remove_tag_from_all(self, tag):
        if tag in self._lunches_by_tag:
            for lunch_id in self._lunches_by_tag[tag]:
                self.remove_tag(lunch_id, tag)
