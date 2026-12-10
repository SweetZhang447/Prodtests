"""Small helpers for batching work and reporting progress."""


def chunk(items, size):
    """Split items into consecutive lists of at most `size` elements."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i:i + size] for i in range(0, len(items), size)]


def percent_done(completed, total):
    """Return completion as a whole-number percentage.

    An empty workload (``total == 0``) has nothing left to do, so it is
    reported as 100% complete.
    """
    if total == 0:
        return 100
    return round(completed / total * 100)


def batch_count(n_items, size):
    """Return how many batches chunk() produces for n_items items."""
    if size <= 0:
        raise ValueError("size must be positive")
    return -(-n_items // size)
