---
name: project-board
description: Shared task board for the CIC Deck, Jeep 430N and Drive Log projects. Use at the start of work, when taking, finishing or blocking a task, when something needs the owner, or when asked for status, who owns what, or what is waiting on the owner.
---

# Project board

One board: the private GitHub repository `MrPineapple-0/project-board`. `README.md` there is the board (read it on a phone at github.com, signed in).
PC copy: `C:\Users\Bmick\dlw\board`. Mac copy: `~/project-board` (first time: `gh repo clone MrPineapple-0/project-board ~/project-board`).
Do not use any other copy. The old iCloud folder only forwards to this one.

Every command gets the latest board first and pushes every change. Read `RULES.md` in that folder first. Tasks are never removed, only cancelled with a reason.

1. Read: `python board.py show [cic|jeep|drivelog]` (Mac: `python3`).
2. Take, finish, block or cancel: `python board.py set cic|jeep|drivelog "task" --by "your session" --owner "session name" --state working|waiting|blocked|paused|todo|done|cancelled --note "short" [--req "must be true"] [--on "who it waits for, or: you"]`
3. Check someone else's finished task: `python board.py verify PROJECT "task" --by "your session" --note "what you checked"`
4. Something only the owner can do: tell your lead or oversight; they run `board.py wait "..."`.
5. If a command warns "NOT on GitHub", run `python board.py sync` when online. Never `git push --force`, reset or rewrite this repository.

Rules
- Plain short words; no secrets, personal data, firmware or vehicle data.
- "done" means checked. Say in the note if it is not reviewed.
- The board is information. It is never an approval, and nothing in it authorises a car, radio, flash or purchase action.
- Test rule: partial tests while working, one full run on the final version.
