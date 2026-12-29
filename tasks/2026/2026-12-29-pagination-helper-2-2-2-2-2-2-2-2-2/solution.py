from math import ceil
from typing import List, Any, Dict

def paginate(items: List[Any], page: int = 1, per_page: int = 10) -> Dict[str, Any]:
    if per_page <= 0:
        raise ValueError("per_page must be positive")

    total_items = len(items)
    total_pages = ceil(total_items / per_page) if total_items > 0 else 0

    # clamp page to at least 1
    page = max(1, page)

    # if page beyond total_pages, return empty slice
    start = (page - 1) * per_page
    end = start + per_page

    # slice safely: if start >= total_items, items will be empty
    page_items = items[start:end]

    has_prev = page > 1
    has_next = page < total_pages

    return {
        "items": page_items,
        "total_items": total_items,
        "total_pages": total_pages,
        "page": page,
        "per_page": per_page,
        "has_prev": has_prev,
        "has_next": has_next,
    }
