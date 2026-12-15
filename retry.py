import time


def retry(fn, attempts=3, base_delay=0.5):
    """Call fn, retrying with exponential backoff on exception."""
    for i in range(attempts):
        try:
            return fn()
        except Exception:
            if i == attempts - 1:
                raise
            time.sleep(base_delay * (2 ** i))
