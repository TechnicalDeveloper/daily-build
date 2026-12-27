# Pagination Helper

## What to build

Implement a pagination helper class in `solution.py`. The class must accept any iterable and return an object describing the requested page.

## Signature

```python
class Pagination:
    def __init__(self, items, page=1, per_page=10):
        ...
```

The instance should provide:
- `items`: original items as a list
- `total`: total number of original items
- `total_pages`: number of pages; `0` when there are no items
- `has_previous`: property; `True` when the current page is not the first page
- `has_next`: property; `True` when the current page is not the last page
- iteration and `len()`: iterate over / count the current page's items only

## Edge cases

- `page` and `per_page` are one-based and positive; otherwise raise `ValueError`.
- Requesting a page beyond `total_pages` must raise `IndexError`.
- An empty collection is valid only for `page=1`; it yields an empty current page.
- The last page may contain fewer than `per_page` items.
