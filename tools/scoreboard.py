"""Game math: XP, level, streak, hours this week, badges.

Reads only tracking/done.csv. Standard library only. No internet.

Run:  python tools/scoreboard.py
Test: python tools/scoreboard.py --today 2026-12-02
"""
import argparse
import csv
from datetime import date, timedelta
from pathlib import Path

# Keep the same as context/game-rules.md
XP_PER_HOUR = 10
XP_FINISHED = 20
XP_EARLY = 30          # more, when finished EARLY_DAYS or more before the due date
EARLY_DAYS = 2
XP_PER_LEVEL = 100
LEVEL_NAMES = {1: "Starter", 2: "Planner", 3: "Focused", 4: "Achiever", 5: "Scholar"}
TOP_LEVEL_NAME = "A-Champion"  # level 6 and up
STREAK_HOURS = 1       # a streak day needs at least this many hours
ON_FIRE_DAYS = 3
DEEP_WORK_HOURS = 4
WEEK_WARRIOR_HOURS = 10

DONE_FILE = Path(__file__).resolve().parent.parent / "tracking" / "done.csv"


def show(x):
    """Show 4.0 as 4 and 3.5 as 3.5."""
    return f"{x:.2f}".rstrip("0").rstrip(".")


def read_sessions(today):
    """Read done.csv. Keep sessions on or before today."""
    sessions = []
    with open(DONE_FILE, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            try:
                day = date.fromisoformat(row["date"].strip())
                hours = float(row["hours"])
                due_text = (row.get("due_date") or "").strip()
                due = date.fromisoformat(due_text) if due_text else None
            except (ValueError, KeyError, AttributeError):
                print(f"WARNING: skipped a row I could not read: {row}")
                continue
            if day <= today:
                finished = (row.get("finished") or "").strip().lower() == "yes"
                sessions.append({"day": day, "hours": hours, "finished": finished, "due": due})
    return sessions


def is_early(s):
    return s["finished"] and s["due"] is not None and (s["due"] - s["day"]).days >= EARLY_DAYS


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--today", help="YYYY-MM-DD, for testing")
    args = parser.parse_args()
    today = date.fromisoformat(args.today) if args.today else date.today()

    sessions = read_sessions(today)
    if not sessions:
        print("No sessions yet. Type /done to start.")
        return

    # XP and level
    xp = 0
    for s in sessions:
        xp += round(s["hours"] * XP_PER_HOUR)
        if s["finished"]:
            xp += XP_FINISHED
        if is_early(s):
            xp += XP_EARLY
    level = 1 + xp // XP_PER_LEVEL
    name = LEVEL_NAMES.get(level, TOP_LEVEL_NAME)
    to_next = level * XP_PER_LEVEL - xp

    # Hours per day
    hours_by_day = {}
    for s in sessions:
        hours_by_day[s["day"]] = hours_by_day.get(s["day"], 0) + s["hours"]
    study_days = {d for d, h in hours_by_day.items() if h >= STREAK_HOURS}

    # Streak: count back from today, or from yesterday if today has no streak day yet
    day = today if today in study_days else today - timedelta(days=1)
    streak = 0
    while day in study_days:
        streak += 1
        day -= timedelta(days=1)

    # Hours this week (Monday to today)
    monday = today - timedelta(days=today.weekday())
    week_hours = sum(h for d, h in hours_by_day.items() if monday <= d <= today)

    # Badges (each earned once, kept forever)
    on_fire = any(  # some day where it and the 2 days before it are all study days
        all(d - timedelta(days=k) in study_days for k in range(ON_FIRE_DAYS))
        for d in study_days
    )
    hours_by_week = {}
    for d, h in hours_by_day.items():
        start = d - timedelta(days=d.weekday())
        hours_by_week[start] = hours_by_week.get(start, 0) + h

    badges = ["First Step"]
    if on_fire:
        badges.append("On Fire")
    if any(h >= DEEP_WORK_HOURS for h in hours_by_day.values()):
        badges.append("Deep Work")
    if any(is_early(s) for s in sessions):
        badges.append("Early Bird")
    if any(h >= WEEK_WARRIOR_HOURS for h in hours_by_week.values()):
        badges.append("Week Warrior")

    print(f"XP: {xp}")
    print(f"Level: {level} {name}")
    print(f"XP to the next level: {to_next}")
    print(f"Streak: {streak} {'day' if streak == 1 else 'days'}")
    print(f"Hours this week: {show(week_hours)}")
    print(f"Badges: {', '.join(badges)}")


if __name__ == "__main__":
    main()
