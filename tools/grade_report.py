"""Grade math: where I stand in each class, and what I need for an A.

Reads tracking/grades.csv (my real grades, private).
If that file does not exist, reads tracking/grades-demo.csv (made-up grades)
and the first line says so.
Standard library only. No internet. Reads only the grades file.

Run: python tools/grade_report.py
"""
import csv
from pathlib import Path

GOAL = 90  # an A in every class; 90% is the A cutoff in my syllabi

ROOT = Path(__file__).resolve().parent.parent
REAL_FILE = ROOT / "tracking" / "grades.csv"
DEMO_FILE = ROOT / "tracking" / "grades-demo.csv"


def number(text):
    """Turn a cell into a number. An empty cell gives None."""
    text = (text or "").strip()
    return float(text) if text else None


def show(x):
    """Show 65.0 as 65 and 8.333 as 8.33."""
    return f"{x:.2f}".rstrip("0").rstrip(".")


def course_row(course, rows, warnings):
    """Build one table row for one course."""
    weights = [number(r["weight_percent"]) for r in rows]
    graded_rows = [r for r in rows if number(r["my_score"]) is not None]

    # No weights on Pilot: do not guess.
    if all(w is None for w in weights):
        not_graded = [r["item"] for r in rows if number(r["my_score"]) is None]
        note = (f"No weights on Pilot. Grade not calculated. "
                f"{len(graded_rows)} of {len(rows)} items graded. "
                f"Not graded yet: {', '.join(not_graded) or 'none'}.")
        return f"| {course} | - | - | - | - | - | {note} |"

    total = sum(w for w in weights if w is not None)
    if abs(total - 100) > 0.1:
        warnings.append(f"WARNING: {course} weights add up to {show(total)}, not 100.")

    graded = 0.0  # graded so far
    points = 0.0  # points earned
    for r in graded_rows:
        weight = number(r["weight_percent"]) or 0
        top = number(r["max_score"])
        if not top:
            warnings.append(f"WARNING: {course}, {r['item']}: max_score is empty or 0. Row skipped.")
            continue
        graded += weight
        points += weight * number(r["my_score"]) / top

    percent = round(points / graded * 100, 1) if graded else None
    percent_text = f"{percent:.1f}" if percent is not None else "-"
    left = 100 - graded  # still to come

    if left <= 0.1:  # nothing left (Pilot rounds, so allow 0.1)
        needed_text = "final"
        status = "A done" if percent is not None and percent >= GOAL else "A out of reach"
    else:
        needed = max(round((GOAL - points) / left * 100, 1), 0.0)
        needed_text = f"{needed:.1f}"
        if needed <= GOAL:
            status = "A on track"
        elif needed <= 100:
            status = "A at risk"
        else:
            status = "A out of reach"

    left_text = show(max(left, 0))
    return (f"| {course} | {show(graded)} | {show(points)} | {percent_text} | "
            f"{left_text} | {needed_text} | {status} |")


def main():
    path = REAL_FILE if REAL_FILE.exists() else DEMO_FILE
    if path == DEMO_FILE:
        print("DEMO GRADES: made up, not my real grades.")
        print()
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print("No grades in the file yet.")
        return

    warnings = []
    for r in rows:
        score, top = number(r["my_score"]), number(r["max_score"])
        if score is not None and top is not None and score > top:
            warnings.append(f"WARNING: {r['course']}, {r['item']}: my_score {show(score)} "
                            f"is bigger than max_score {show(top)}.")

    courses = {}  # course name -> its rows, in file order
    for r in rows:
        courses.setdefault(r["course"].strip(), []).append(r)

    print(f"| Course | Graded so far | Points earned | My percent so far | "
          f"Still to come | Needed on the rest for {GOAL} | A status |")
    print("|---|---|---|---|---|---|---|")
    for course, course_rows in courses.items():
        print(course_row(course, course_rows, warnings))

    if warnings:
        print()
        for w in warnings:
            print(w)


if __name__ == "__main__":
    main()
