from math import ceil


class Pagination:
    '''A small helper that slices an iterable into pages.

    The constructor accepts the full collection plus page and per_page
    values, then computes the items that belong to the requested page.
    '''

    def __init__(self, items, page=1, per_page=10):
        self.items = list(items)
        self.page = page
        self.per_page = per_page

        if self.per_page <= 0:
            raise ValueError('per_page must be positive')
        if self.page <= 0:
            raise ValueError('page must be positive')

        self.total = len(self.items)
        self.total_pages = ceil(self.total / self.per_page) if self.total else 0

        if self.total_pages == 0:
            if self.page != 1:
                raise IndexError('page out of range')
            self._page_items = []
        elif self.page > self.total_pages:
            raise IndexError('page out of range')
        else:
            start = (self.page - 1) * self.per_page
            self._page_items = self.items[start:start + self.per_page]

    def __len__(self):
        return len(self._page_items)

    def __iter__(self):
        return iter(self._page_items)

    @property
    def has_previous(self):
        return self.page > 1

    @property
    def has_next(self):
        return self.page < self.total_pages
