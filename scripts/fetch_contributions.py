#!/usr/bin/env python3
"""Fetch public contribution data and save the profile calendar as JSON."""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

USERNAME = os.environ.get("GH_PROFILE_USER", "Mjaswanth2005")
URL = f"https://github.com/users/{USERNAME}/contributions"
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "contributions.json"


def parse_count(text: str) -> int:
    if re.search(r"\bno contributions?\b", text, re.IGNORECASE):
        return 0
    match = re.search(r"\b(\d+)\s+contributions?\b", text, re.IGNORECASE)
    if match is None:
        raise ValueError(f"Could not read a contribution count from tooltip: {text!r}")
    return int(match.group(1))


def fetch_days() -> list[dict[str, int | str]]:
    response = requests.get(
        URL, headers={"User-Agent": "Mjaswanth2005-profile-readme/1.0"}, timeout=30
    )
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    cells = soup.select("td.ContributionCalendar-day[data-date]")
    if not cells:
        raise RuntimeError("GitHub returned no contribution calendar cells.")

    days = []
    for cell in cells:
        cell_id = cell.get("id")
        tooltip = (
            soup.find("tool-tip", attrs={"for": cell_id}) if cell_id else None
        )
        tooltip_text = (
            tooltip.get_text(" ", strip=True)
            if tooltip
            else str(cell.get("aria-label", ""))
        )
        date = cell.get("data-date")
        if not date:
            continue
        days.append(
            {
                "date": date,
                "count": parse_count(tooltip_text),
                "level": int(cell.get("data-level", 0)),
            }
        )

    if not days:
        raise RuntimeError("GitHub's contribution calendar contained no dated days.")
    return sorted(days, key=lambda day: str(day["date"]))


def current_streak(days: list[dict[str, int | str]]) -> int:
    index = len(days) - 1
    today = dt.date.today().isoformat()
    if str(days[index]["date"]) == today and int(days[index]["count"]) == 0:
        index -= 1
    streak = 0
    while index >= 0 and int(days[index]["count"]) > 0:
        streak += 1
        index -= 1
    return streak


def build_data(days: list[dict[str, int | str]]) -> dict[str, object]:
    total = sum(int(day["count"]) for day in days)
    active_days = sum(int(day["count"]) > 0 for day in days)
    return {
        "username": USERNAME,
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "range": {"start": days[0]["date"], "end": days[-1]["date"]},
        "total_contributions": total,
        "active_days": active_days,
        "current_streak": current_streak(days),
        "best_day": max(days, key=lambda day: int(day["count"])),
        "days": days,
    }


if __name__ == "__main__":
    try:
        calendar = build_data(fetch_days())
    except (requests.RequestException, RuntimeError, ValueError) as error:
        print(f"Contribution update failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(calendar, indent=2) + "\n", encoding="utf-8")
    print(
        f"Wrote {OUTPUT}: {calendar['total_contributions']} contributions "
        f"across {len(calendar['days'])} days."
    )
