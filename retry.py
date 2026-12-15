import random
import time


def retry(fn, attempts=3, base_delay=0.5, jitter=0.1, max_delay=10.0):
    """Call fn, retrying with exponential backoff on exception."""
    for i in range(attempts):
        try:
            return fn()
        except Exception:
            if i == attempts - 1:
                raise
            time.sleep(min(base_delay * (2 ** i), max_delay) + random.uniform(0, jitter))
