# Pagination Helper

Create a function `paginate(items, page=1, per_page=10)` that returns a dictionary with the following keys:
- `items`: list of items for the requested page (or empty list if page is out of range)
- `total_items`: total number of items
- `total_pages`: total number of pages
- `page`: the actual page number used (clamped to at least 1)
- `per_page`: number of items per page
- `has_prev`: boolean, True if there is a previous page
- `has_next`: boolean, True if there is a next page

Rules:
- If `page` < 1, treat it as 1.
- If `per_page` <= 0, raise a `ValueError`.
- If the list is empty, `total_pages` should be 0, `has_prev` and `has_next` both `False`.
- If `page` exceeds `total_pages`, return an empty list for `items` but still provide correct metadata (e.g., `total_pages`).
