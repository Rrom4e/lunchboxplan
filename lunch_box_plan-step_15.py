# === Stage 15: Постраничный вывод ===
# Project: LunchBoxPlan
import math


def calculate_page_count(total_items, page_size):
    if page_size <= 0:
        return 0
    return max(1, math.ceil(total_items / page_size))


def get_page_bounds(page, page_size, total_items):
    if page <= 0:
        return 0, 0
    total_pages = calculate_page_count(total_items, page_size)
    page = min(max(page, 1), total_pages)
    start = (page - 1) * page_size
    end = min(start + page_size, total_items)
    return start, end


def get_page_number(page, total_pages):
    if total_pages <= 0:
        return 1
    return min(max(page, 1), total_pages)


def build_pagination(page, page_size, total_items):
    total_pages = calculate_page_count(total_items, page_size)
    current = get_page_number(page, total_pages)
    start, end = get_page_bounds(page, page_size, total_items)
    prev_page = current - 1 if current > 1 else None
    next_page = current + 1 if current < total_pages else None
    return {
        "current": current,
        "total": total_pages,
        "page_size": page_size,
        "total_items": total_items,
        "start_index": start,
        "end_index": end,
        "has_prev": prev_page is not None,
        "prev_page": prev_page,
        "has_next": next_page is not None,
        "next_page": next_page,
    }
