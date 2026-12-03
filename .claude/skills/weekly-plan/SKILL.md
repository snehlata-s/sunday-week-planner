---
name: weekly-plan
description: Make the Sunday week plan. Collects deadlines, scores them, plans study blocks up to Sunday, and adds my grades and the game scoreboard. Run with /weekly-plan.
model: sonnet
---

# /weekly-plan

Make one plan page and one blocks file. Follow `CLAUDE.md` the whole time, most of all the never list.

**Days planned:** from now to the end of Sunday. If today is Sunday, plan to the end of next Sunday. If I run it again mid-week, plan only the days that are left.

**Python:** use `python`. If it is not found, try `py`, then `C:\Users\personal\anaconda3\python.exe`. If none works, tell me, let the verifier do the math checks, and write "Python check not run" in the header.

**Today:** get the date and time with
`python -c "from datetime import datetime; print(datetime.now().strftime('%Y-%m-%d %A %H:%M'))"`

## Steps, in order

1. Read `CLAUDE.md`, `context/profile.md`, `context/priority-rubric.md` and `memory/calibration.md`.
2. Read `memory/process.md` and `tracking/done.csv`, and the newest plan in `plan/` (a status I changed to "done" there counts). Carry forward unfinished items. Skip items marked done, and items logged with `finished = yes`.
3. Collect deadlines from `context/syllabi/`, `deadlines/changes.md` and `deadlines/my-notes.md`. List every item due in the next 14 days, each with a word-for-word quote.
   - A line in `deadlines/my-notes.md` that says "submitted" or "done" means finished: do not plan it.
   - A date only in `deadlines/changes.md` (no `(confirmed by me)`) is **unconfirmed**: list it, do not schedule it, ask me.
   - If a confirmed newer line (my notes, or a line marked `(confirmed by me)`) disagrees with a syllabus line, use the newer line, and show both under Risks: "Syllabus said … · Using …".
   - An item with no known date goes to "Questions for you".
4. Build the free windows from now to Sunday: study windows, minus fixed commitments (`context/fixed-commitments.csv`), sleep, and the protected Saturday afternoon.
5. Score each item with `context/priority-rubric.md`, one criterion at a time, with a quote for each. Hours left = item hours (my notes, or the default in `context/profile.md`) minus hours already logged for it in `tracking/done.csv`.
6. Send every scorecard to the `verifier` subagent. Send only: the scorecard, the free windows, and the names of the source files. Never send your reasoning. If it fails a question, fix only that item and resend. At most 2 fixes. If it still fails, move the item to "Questions for you", do not schedule it, and log it as `unverified`.
7. Place blocks, highest score first, into free windows:
   - no block over 2.5 hours, 30 hours at most in total,
   - one 30-minute block named `Buffer` each day (it counts toward the 30 hours),
   - every item due within 48 hours gets a block before its deadline, and no block comes after its item's deadline,
   - follow the shape in `context/ideal-week.md` (hardest item in the morning, blocks of 2 hours or less with breaks, nothing after 21:00).
   - Ties: run `python tools/grade_report.py`; the item from a class whose A is "at risk" or "out of reach" goes first.
   - If it will not fit in 30 hours, do not go over. Put what does not fit under Risks and ask me.
8. Write `plan/week-YYYY-MM-DD-blocks.csv` (date = today; columns `date,start,end,item,hours`). Run `python tools/check_plan.py plan/week-YYYY-MM-DD-blocks.csv`. Fix the blocks until it prints `ALL CHECKS PASS`.
9. Run `python tools/grade_report.py`. Copy its output into "Grades now", exactly.
10. Run `python tools/scoreboard.py`. Copy its output into "Scoreboard", exactly.
11. Send the finished plan to the verifier, with the blocks file, the free windows, and both printouts. Same fix rule as step 6.
12. Write `plan/week-YYYY-MM-DD.md` in the shape of `templates/week-template.md`: all eight parts, in order.
13. Append one line per item to `memory/process.md`:
    `run date · item · course · due date · score · band · hours planned · status` (status: planned, done, dropped or unverified). Never a grade.

## File rules
- Write only these 2 new files in `plan/`. Never overwrite a file from an earlier run: if the name exists, add `-2` (then `-3`, …) to both files.
- You may rewrite the blocks file you made in this same run while fixing it (steps 8 and 11).
- Never write to `context/`, `tracking/`, `CLAUDE.md` or `memory/calibration.md`.
- Never run `/calibrate`.

## At the end
Tell me in chat, in a few lines: the plan file name, the top 3 items, the week total, and how many questions I need to answer.
