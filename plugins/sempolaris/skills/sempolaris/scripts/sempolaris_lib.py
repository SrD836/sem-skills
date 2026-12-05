"""Shared helpers for the sempolaris scripts. Standard library only (Python 3.8+)."""
import json
import re

DAYS_WEEKDAYS = 5


def load_compass(path):
    """Read a compass file. Raises ValueError with a readable message instead of a traceback."""
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except FileNotFoundError:
        raise ValueError("file not found: %s" % path)
    except json.JSONDecodeError as exc:
        raise ValueError("%s is not valid JSON (line %d, column %d): %s" % (path, exc.lineno, exc.colno, exc.msg))
    if not isinstance(data, dict):
        raise ValueError("%s: the top level must be a JSON object" % path)
    return data


def sessions_per_week(cadence):
    """How many sessions a cadence means in one week.

    Understands: daily, weekdays, weekly, "3x/week", "3 x per week", "2/week", "monthly" (0.25).
    Returns None when the text cannot be read, so the caller can report it instead of guessing.
    """
    if not isinstance(cadence, str):
        return None
    text = cadence.strip().lower()
    if text in ("daily", "every day", "each day"):
        return 7.0
    if text in ("weekday", "weekdays", "every weekday", "each weekday"):
        return float(DAYS_WEEKDAYS)
    if text in ("weekly", "every week", "once a week"):
        return 1.0
    if text in ("monthly", "every month", "once a month"):
        return 0.25
    match = re.fullmatch(r"(\d+(?:\.\d+)?)\s*(?:x|times)?\s*(?:/|per|a|each)\s*week", text)
    if match:
        return float(match.group(1))
    return None


def rule_minutes_per_week(rule):
    """Planned minutes per week for one rule, or None if the cadence or minutes are unreadable."""
    n = sessions_per_week(rule.get("cadence"))
    minutes = rule.get("minutes")
    if n is None or not isinstance(minutes, (int, float)) or isinstance(minutes, bool) or minutes <= 0:
        return None
    return n * minutes


def all_rules(compass):
    """Yield (value, rule) for every rule in a compass, tolerating missing lists."""
    for value in compass.get("values") or []:
        if not isinstance(value, dict):
            continue
        for rule in value.get("rules") or []:
            if isinstance(rule, dict):
                yield value, rule


def fmt_hours(minutes):
    return "%.1f h" % (minutes / 60.0)
