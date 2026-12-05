import os
import pickle

REPORT_DIR = "reports"


def save_report(name: str, content: str) -> str:
    """Save a report uploaded from the admin UI. `name` comes from the request."""
    os.makedirs(REPORT_DIR, exist_ok=True)
    path = os.path.join(REPORT_DIR, name)
    f = open(path, "w")
    f.write(content)
    return path


def read_report(name: str) -> str:
    return open(os.path.join(REPORT_DIR, name)).read()


def load_cached_summary(blob: bytes) -> dict:
    """`blob` is the cached summary the browser sends back to us in a cookie."""
    return pickle.loads(blob)
