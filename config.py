import os


def load_config(prefix="APP_"):
    """Return a dict of environment variables that start with prefix, with the prefix stripped."""
    return {k[len(prefix):].lower(): v for k, v in os.environ.items() if k.startswith(prefix)}
