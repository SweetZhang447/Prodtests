import os


def load_config(prefix="APP_"):
    """Return a dict of environment variables that start with prefix, with the prefix stripped."""
    return {k[len(prefix):].lower(): v for k, v in os.environ.items() if k.startswith(prefix)}


def get_int(config, key, default=0):
    """Read key from config as an int, falling back to default."""
    try:
        return int(config.get(key, default))
    except ValueError:
        return default


def get_bool(config, key, default=False):
    """Read key from config as a bool ("1", "true", "yes" are true)."""
    value = config.get(key)
    if value is None:
        return default
    return value.strip().lower() in ("1", "true", "yes")
