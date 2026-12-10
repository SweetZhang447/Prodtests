"""Small helpers for batching work and reporting progress."""


def chunk(items, size):
    """Split items into consecutive lists of at most `size` elements."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def percent_done(completed, total):
    """Return completion as a whole-number percentage."""
    return round(completed / total * 100)


def batch_count(n_items, size):
    """Return how many batches chunk() produces for n_items items."""
    if size <= 0:
        raise ValueError("size must be positive")
    return n_items // size
