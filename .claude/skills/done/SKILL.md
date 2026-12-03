---
name: done
description: Log one study session for the game. Use /done <item> <hours>, and add "finished" when the item is complete. Example: /done SPSS project 2
argument-hint: <item> <hours> [finished]
---

# /done

Log one study session in `tracking/done.csv`, then show the scoreboard.

The input is: $ARGUMENTS

## Steps
1. **Read the input.**
   - If the last word is `finished`, then finished = `yes`. Remove that word. Otherwise finished = `no`.
   - The last word left must be a number of hours above 0. If it is not, ask me for the hours.
   - The words before it are the item.
2. **Find the item.** Open the newest plan in `plan/` (the `week-YYYY-MM-DD.md` with the latest date; with `-2`, `-3`, take the highest). Find the item in its Summary table. Take the item name, course and due date (`YYYY-MM-DD`) from there.
   - More than one match: ask me which one.
   - No match: ask me for the course. Use my words as the item name, and leave the due date empty.
3. **Get today's date:** `python -c "from datetime import date; print(date.today())"`
4. **Append one row** to `tracking/done.csv`. Use Python's csv module, so a comma in a name is safe:
   ```
   python -c "import csv,sys; csv.writer(open('tracking/done.csv','a',newline='',encoding='utf-8'),lineterminator='\n').writerow(sys.argv[1:])" "DATE" "ITEM" "COURSE" "HOURS" "yes-or-no" "DUE_DATE"
   ```
   Columns: `date,item,course,hours,finished,due_date`.
5. **Run** `python tools/scoreboard.py` and show its output exactly.
6. **Add one short cheer line**, like "Nice work, 2 more hours toward that A!"

## Rules
- Write only that one row. Do not change any other file: not the plan, not `memory/process.md`.
- Never change or delete an old row in `tracking/done.csv`.
- Python: use `python`; if it is not found, try `py`, then `C:\Users\personal\anaconda3\python.exe`.
