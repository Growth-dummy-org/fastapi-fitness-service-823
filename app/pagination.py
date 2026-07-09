# extra helper (build variant 3)


def paginate(items, page=1, size=20):
    start = (page - 1) * size
    return items[start:start + size]
