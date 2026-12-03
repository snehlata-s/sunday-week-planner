# Build log

Copy this block after every session and fill it in.

## Date
- I asked:
- The plan said:
- I changed:
- What did not work:
- What I checked by hand:

---

## 2026-12-02 (session started December 1)
- I asked: Claude Code to read DESIGN.md and, in plan mode, list every folder and file with one line each, before building anything. After I approved the plan, I asked it to build the harness, create the Sunday 6:00 PM "Weekly plan" scheduled task, and then I ran `/weekly-plan` for the first time.
- The plan said: 29 new files in 9 folders. Build order: real data first, then rule files, then the 3 Python tools (tested against the numbers in DESIGN.md), then the verifier and the 3 skills, then `CLAUDE.md` last. Do not run `/weekly-plan` during the build. The first real plan (`plan/week-2026-12-02.md`) put the MKT 7910 final project deck and demo first (score 18, Do first), the GitHub repository second (16, Do first) and MKT 7950 Exam 2 prep third (14, This week). It planned 24.25 hours (cap 30), passed all 6 Python checks, and asked me 6 questions.
- I changed: presentation practice from 2 to 3 hours in `context/profile.md`, because I have two presentations (December 3 and December 9) and want more speaking practice. My answers to the plan's questions: nothing for the final project is due December 11 (Tahir's email replaced that date); I do not know the weight of the MKT 7350 group presentation, so plan 3 hours of practice for it; the repository needs about 1.5 hours tonight, not 6, and I will work after 21:00 because it is due at 11:59 pm.
- What did not work: the repository item got 6 hours by default (the "project or case study" default), but it really needed about 1.5 hours. The verifier failed the first plan draft on question 4, because "Grades now" was a placeholder instead of the table from `tools/grade_report.py`. After the fix, it answered "Confirmed."
- What I checked by hand:
  - In the first plan: the 6 items and dates match my real deadlines. SPSS, the Startup Project and Assignment 7 are not planned. No study block is during my Tuesday, Wednesday or Thursday classes. The grades match Pilot.
  - The tool results matched the numbers I worked out by hand in DESIGN.md. Made-up demo grades: MKT 7910 92.3% so far, needs 85.7, A on track; MKT 7500 88.0%, needs 96.0, A at risk; MKT 7950 and MKT 7350 print "No weights on Pilot." The scoreboard test gave XP 55, Level 1 Starter, 45 XP to the next level, a 2-day streak, 3.5 hours this week and the First Step badge.
