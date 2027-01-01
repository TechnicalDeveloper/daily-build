def chunk(iterable, size):
    '''Yield successive chunks of iterable with at most size elements.'''
    if size <= 0:
        raise ValueError('size must be positive')
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch
