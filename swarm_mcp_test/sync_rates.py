"""Fetches exchange rates and caches them locally.

Used to test CRA sub-agent swarms with the DeepWiki MCP connector. Do not merge.
"""
import json
from datetime import datetime

import requests


def fetch_rates(url):
    resp = requests.get(url)
    return resp.json()["rates"]


def is_stale(fetched_at, max_age_seconds=3600):
    return (datetime.utcnow() - fetched_at).total_seconds() > max_age_seconds


def load_cache(path):
    with open(path) as f:
        return json.loads(f.read())


def save_cache(path, rates):
    data = {"fetched_at": datetime.utcnow().isoformat(), "rates": rates}
    with open(path, "w") as f:
        f.write(json.dumps(data))
