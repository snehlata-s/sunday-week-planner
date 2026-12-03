# Sunday Week Planner

A Claude Code harness that turns my syllabi, professors' announcements, notes and grades into one Sunday plan page, so I can aim for an A in every class.

## Who it is for
Me first. Also any graduate student with three or more courses and deadlines in many places.

## How to run it
1. Open this folder in the Claude desktop app's Code tab, or in Claude Code.
2. Type `/weekly-plan`.
3. Log study time with `/done <item> <hours>`, for example `/done SPSS project 2`. Add `finished` when the item is complete.
4. When a score is wrong, type `/calibrate <plan file> <one sentence>`.

To run the checks alone:
```
python tools/check_plan.py plan/<file>-blocks.csv
python tools/grade_report.py
python tools/scoreboard.py
```

## What you see
One page in `plan/week-YYYY-MM-DD.md`, with eight parts:
1. Header (date, days planned, demo warning)
2. Summary table: every item due in the next 14 days, with its source, score (4–20) and band
3. Grades now: my percent in each class, and what I need on the rest for an A
4. Scoreboard: XP, level, streak, badges
5. Day-by-day plan, today to Sunday
6. Risks
7. Questions for you
8. Scorecards, each checked by a separate verifier

Plus `plan/week-YYYY-MM-DD-blocks.csv`, which `tools/check_plan.py` checks.

## Privacy and demo mode
- My real grades stay on my laptop in `tracking/grades.csv`. That file is in `.gitignore`, so it never goes to GitHub.
- My plan pages (`plan/`) are in `.gitignore` too, because they show my grades.
- A copy from GitHub has no `tracking/grades.csv`, so it runs with the made-up grades in `tracking/grades-demo.csv`, and every page says "DEMO GRADES: made up, not my real grades."

## What does not work yet
- No calendar file (.ics) output. The plan page and the blocks CSV are all for now.
- No calendar or course-site connection. I paste dates and announcements into files by hand, and type grades from Pilot.
- The Sunday 6 PM run needs my laptop awake. If it is asleep, I type `/weekly-plan` myself.
- `tools/check_plan.py` checks sleep, classes and Saturday afternoon, but not the study-window edges (9:00 or 10:00 to 21:00). The verifier checks those.
- `/weekly-plan` has not had its first real run yet.

## How it was built
I wrote `DESIGN.md` and gave it to Claude Code. Claude Code worked in plan mode first: it listed every file with one line each, I read the plan and changed one thing (presentation practice: 3 hours, not 2), and then it built the folder and tested the three Python tools against the numbers in `DESIGN.md`.
