"""Check the math of a week plan.

Reads a blocks CSV (date,start,end,item,hours) and context/fixed-commitments.csv.
Prints one PASS or FAIL line for each of the 6 checks.
The last line is ALL CHECKS PASS or N CHECKS FAIL.
Standard library only. No internet.

Run: python tools/check_plan.py plan/week-YYYY-MM-DD-blocks.csv
"""
import csv
import sys
from datetime import date
from pathlib import Path

# Keep the same as context/profile.md
MAX_BLOCK_HOURS = 2.5
WEEKLY_CAP_HOURS = 30
SLEEP_START = "23:00"
SLEEP_END = "07:00"
PROTECTED_DAY = "Saturday"
PROTECTED_START = "12:00"
PROTECTED_END = "18:00"

FIXED_FILE = Path(__file__).resolve().parent.parent / "context" / "fixed-commitments.csv"
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def minutes(hhmm):
    """Turn "18:30" into 1110 minutes after midnight."""
    hours, mins = hhmm.strip().split(":")
    return int(hours) * 60 + int(mins)


def overlap(start1, end1, start2, end2):
    return start1 < end2 and start2 < end1


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def main():
    if len(sys.argv) != 2:
        print("Use: python tools/check_plan.py plan/week-YYYY-MM-DD-blocks.csv")
        sys.exit(2)

    blocks = []
    for row in read_csv(sys.argv[1]):
        day = date.fromisoformat(row["date"].strip())
        blocks.append({
            "date": day.isoformat(),
            "weekday": WEEKDAYS[day.weekday()],
            "start": minutes(row["start"]),
            "end": minutes(row["end"]),
            "item": row["item"].strip(),
            "hours": float(row["hours"]),
            "text": f'{row["date"].strip()} {row["start"].strip()}-{row["end"].strip()} {row["item"].strip()}',
        })
    fixed = read_csv(FIXED_FILE)

    checks = []  # each check: (title, list of problems)

    # 1. Every block is 2.5 hours or less, and its hours match end minus start.
    problems = []
    for b in blocks:
        length = (b["end"] - b["start"]) / 60
        if length <= 0 or length > MAX_BLOCK_HOURS:
            problems.append(f'{b["text"]} is {length:g} hours long')
        elif abs(length - b["hours"]) > 0.01:
            problems.append(f'{b["text"]} says {b["hours"]:g} hours, but end minus start is {length:g}')
    checks.append((f"Every block is {MAX_BLOCK_HOURS:g} hours or less, and its hours match end minus start", problems))

    # 2. The total is 30 hours or less.
    total = sum((b["end"] - b["start"]) / 60 for b in blocks)
    problems = [f"total is {total:g} hours"] if total > WEEKLY_CAP_HOURS else []
    checks.append((f"The total is {WEEKLY_CAP_HOURS} hours or less ({total:g} hours)", problems))

    # 3. No block overlaps a fixed commitment (match by weekday name or by date).
    problems = []
    for b in blocks:
        for f in fixed:
            day = f["day"].strip()
            if day.lower() not in (b["weekday"].lower(), b["date"]):
                continue
            if overlap(b["start"], b["end"], minutes(f["start"]), minutes(f["end"])):
                problems.append(f'{b["text"]} overlaps {f["what"]} ({day} {f["start"]}-{f["end"]})')
    checks.append(("No block overlaps a fixed commitment", problems))

    # 4. No block is between 23:00 and 7:00.
    problems = [b["text"] for b in blocks
                if b["start"] < minutes(SLEEP_END) or b["end"] > minutes(SLEEP_START)]
    checks.append((f"No block is between {SLEEP_START} and {SLEEP_END}", problems))

    # 5. No block is on Saturday between 12:00 and 18:00.
    problems = [b["text"] for b in blocks
                if b["weekday"] == PROTECTED_DAY
                and overlap(b["start"], b["end"], minutes(PROTECTED_START), minutes(PROTECTED_END))]
    checks.append((f"No block is on {PROTECTED_DAY} between {PROTECTED_START} and {PROTECTED_END}", problems))

    # 6. No two blocks overlap.
    problems = []
    for i, a in enumerate(blocks):
        for b in blocks[i + 1:]:
            if a["date"] == b["date"] and overlap(a["start"], a["end"], b["start"], b["end"]):
                problems.append(f'{a["text"]} overlaps {b["text"]}')
    checks.append(("No two blocks overlap", problems))

    # Print the results.
    failed = 0
    for number, (title, problems) in enumerate(checks, start=1):
        if problems:
            failed += 1
            print(f"FAIL {number}. {title}")
            for p in problems:
                print(f"     - {p}")
        else:
            print(f"PASS {number}. {title}")
    print("ALL CHECKS PASS" if failed == 0 else f"{failed} CHECKS FAIL")


if __name__ == "__main__":
    main()
