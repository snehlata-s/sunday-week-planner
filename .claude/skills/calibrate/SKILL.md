---
name: calibrate
description: Turn one correction from Sneh into one general scoring rule, saved only after Sneh approves. Use /calibrate <plan file> <one sentence>.
argument-hint: <plan file> <one sentence about what was scored wrong>
disable-model-invocation: true
---

# /calibrate

Only Sneh starts this. `/weekly-plan` never calls it.

The input is: $ARGUMENTS
Example: `/calibrate plan/week-2026-12-06.md The demo got Others depend on it = 3. A demo is a 5.`

## Steps
1. Read the plan file named in the input, `context/priority-rubric.md` and `memory/calibration.md`.
2. Find the scorecard and the criterion the sentence is about. Say which rubric line was read wrong, and quote it word for word.
3. Propose **one general rule**: it must work for every future item, not only this one. Write it in this shape:
   ```
   ## Rule N · YYYY-MM-DD
   - Rule: <the rule, one sentence>
   - Reason: <why, one sentence, quoting the rubric line>
   - Correction: "<Sneh's sentence, word for word>" (<plan file>)
   ```
4. Stop and say exactly: **Reply approve to save this rule, or tell me what to change.**
   Save nothing yet.
5. If Sneh asks for a change, fix the rule and ask again (step 4).
6. Only after Sneh replies "approve":
   - Append the rule to `memory/calibration.md`. The first time, replace the line "No rules yet." Never change an older rule.
   - Re-score every scorecard in that plan with the new rule.
   - Show a table of only the scores that changed: item · criterion · old score → new score · new total · new band.
7. Do not edit the plan file. Plans are never overwritten. Say: "Run /weekly-plan again for a new plan that uses this rule."

## Rules
- Write only to `memory/calibration.md`, and only after "approve".
- One correction makes at most one rule.
