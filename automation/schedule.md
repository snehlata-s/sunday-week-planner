# Automation: the Sunday run

## The trigger
A scheduled task in the Claude desktop app:

| Setting | Value |
|---|---|
| Name | Weekly plan |
| When | Every Sunday at 6:00 PM (America/New_York) |
| Folder | this folder (`sunday-week-planner`) |
| Computer | this laptop |
| Instruction | `/weekly-plan` |

If the laptop is asleep at 6 PM, I type `/weekly-plan` myself.

**Status:** set up on December 1, 2026 (task ID `sunday-weekly-plan`). The app may start it a few minutes after 6:00 PM, to spread out the load. It runs only while the Claude desktop app is open. If the app is closed at 6 PM, the task runs the next time I open it.

## How to set it up in the desktop app
1. Open the Claude desktop app and go to the Code tab.
2. Open **Scheduled** tasks in the sidebar and choose to add a **new task**.
3. Name: `Weekly plan`.
4. Instruction: `/weekly-plan`
5. Folder: choose this `sunday-week-planner` folder.
6. Repeat: weekly, on Sunday, at 6:00 PM. Check that the time zone is America/New_York.
7. Save. Then check that the task shows in the list with the next run on Sunday.

(The button names can change a little between app versions. You can also ask Claude in this folder to make the scheduled task for you.)

## What I still do myself, every time
1. Before Sunday 6 PM: paste any new professor announcement into `deadlines/changes.md`, write anything I know (a new date, "submitted") into `deadlines/my-notes.md`, and add any new grade from Pilot to `tracking/grades.csv`.
2. Read the plan (about 10 minutes). Decide what to drop or move. Answer every question.
3. Confirm every unconfirmed date on Pilot or with the professor. Every message to anyone is mine.
4. Mark finished items done.
5. Run `/calibrate` when a score is wrong.
