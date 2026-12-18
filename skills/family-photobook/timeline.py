"""Check calendar ages and rank dated photos locally. No network access."""

import argparse
import calendar
import csv
import json
import re
from datetime import date


def interval(value):
    """Return an inclusive calendar interval without inventing a story day."""
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}", value):
        start = date.fromisoformat(value + "-01")
        return start, start.replace(day=calendar.monthrange(start.year, start.month)[1])
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("Expected YYYY-MM or YYYY-MM-DD")
    day = date.fromisoformat(value)
    return day, day


def exact(value):
    start, end = interval(value)
    if start != end:
        raise ValueError("Birth and photo dates require YYYY-MM-DD")
    return start


def age(birth, day):
    """Count completed months, clamping anniversaries to the last valid day."""
    if day < birth:
        raise ValueError("Story ends before birth")
    months = (day.year - birth.year) * 12 + day.month - birth.month
    anniversary = min(birth.day, calendar.monthrange(day.year, day.month)[1])
    return months - int(day.day < anniversary)


def rank_photos(stream, start, end):
    reader = csv.DictReader(stream)
    if not {"file", "date"}.issubset(reader.fieldnames or []):
        raise ValueError("CSV requires file and date columns")
    ranked = []
    undated = 0
    for row in reader:
        name = (row.get("file") or "").strip()
        if not name or row["date"] is None:
            raise ValueError(f"Incomplete CSV row {reader.line_num}")
        value = row["date"].strip()
        if not value:
            undated += 1
            continue
        try:
            day = exact(value)
        except ValueError as error:
            raise ValueError(f"CSV row {reader.line_num}: {error}") from error
        gap = max(0, (start - day).days, (day - end).days)
        ranked.append({"file": name, "date": value, "gap_days": gap})
    return sorted(ranked, key=lambda item: item["gap_days"]), undated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("story", help="YYYY-MM or YYYY-MM-DD")
    parser.add_argument("--birth", help="YYYY-MM-DD")
    parser.add_argument("--photos", help="CSV with date and file columns")
    parser.add_argument("--limit", default=10, type=int)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    result = {"story": args.story}
    try:
        start, end = interval(args.story)
        if args.birth:
            birth = exact(args.birth)
            start = max(start, birth)
            result["completed_months"] = {"min": age(birth, start), "max": age(birth, end)}
        if args.photos:
            with open(args.photos, encoding="utf-8-sig", newline="") as stream:
                photos, skipped = rank_photos(stream, start, end)
            result["candidates"] = photos[:args.limit]
            result["undated_skipped"] = skipped
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
