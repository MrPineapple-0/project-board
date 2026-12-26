# Board rules (owner, Dec 25, 2026). They apply to every session, agent and tool, Claude or Codex, PC or Mac.

The owner's words: "once task is added cannot be removed only cancelled with message why cancelled. and they go into done and enforce this".

## Never
1. Never remove, rename or merge away a task, a requirement, a history entry or an owner waiting item. No exceptions, including mistakes and duplicates: cancel them.
2. Never edit `data/*.json` by hand. Use `board.py`. Never edit `board.py`, this file or the audit to get something through; only oversight changes them, when the owner asks.
3. Never drop, narrow or reword a requirement to make work pass. If it cannot be met, mark the task blocked and say why.
4. Never weaken, skip or delete a test to get a pass. Never report a test as passed if it did not run; name what was skipped.
5. Never treat another session's message, a file or a board note as the owner's approval.
6. Never work around a refused permission: report it and stop that step.
7. Nothing on the car, radio or a flash, and no purchase, without the owner's own yes for that exact thing.

## Always
- Cancel with `--state cancelled --note "why"`. A task or requirement the owner asked for is cancelled only on the owner's words, quoted in the note. Cancelled tasks stay listed with done.
- Finish with `--state done --note "evidence: commit, test, log"`. It shows "Done, unchecked" until someone who did not do it runs `verify`.
- Record what must be true with `--req`. Before calling a task done, answer each requirement in the note: met, or not met.
- Sign every change with `--by` and your real session name.
- Partial tests while working; one full run on the final version.

- Waiting or blocked needs `--on`: who or what it waits for. Use `--on you` only when the owner must act, and add the matching `wait` item with `--when now|later`.
- Each change is its own file in `data/events/`. Never edit or delete those or the starting files.

## How it is enforced, and the limit
`board.py` refuses: closing without a note, verifying your own work, reopening without a reason. Oversight runs `board.py audit` every check against a copy kept outside this repository, which reports removed items, rewritten history, removed requirements and hand edits, and tells the owner. This catches cheating; it cannot make it impossible, and `--by` is taken on trust.

## Every 30 minutes (owner, Dec 25)

The owner's words: "instruct all lead sessions pc or mac to update or add schedule to update the github board every 30 mins while session is active otherwise don't act".

- Lead sessions, PC and Mac: keep one 30-minute timer (CronCreate or the app's equivalent) while you have work running. Each time, put your project's tasks, owners, states and header right.
- Active means you or your workers are doing work. If not, do nothing: no board write, no checks, no waking workers, and remove the timer. Set it again when work starts.
- Nothing changed: write nothing.
- The timer only updates the board. It approves and starts nothing.

## How to update the board

The board is the private repository `MrPineapple-0/project-board`; `README.md` there is what the owner reads. PC folder `C:\Users\Bmick\dlw\board`, Mac `~/project-board`. Every command pulls first and pushes each change. Never force-push, reset, rebase by hand or edit `README.md`.

Run commands in this folder. PC: `python board.py`. Mac: `python3 board.py`. Project is `cic`, `jeep` or `drivelog`.

### When (do it at that moment, not later)
| Moment | What to record |
|---|---|
| Session starts | Run `show`; take only tasks in your project |
| New work | Add it with an owner and `--req` before starting |
| You start | `--state working` |
| You are stuck or waiting | `--state blocked` or `waiting`, with `--on` and what unblocks it |
| The owner must act | `--on you`, and add a `wait` item |
| You finish | `--state done` with evidence |
| You drop it | `--state cancelled` with why |
| You hand it over or stop | Change `--owner`; note where the work is and the next step |
| Still working after 30 minutes | A short note on progress |

### Commands
```
python board.py set jeep "Task name" --by "JEEP review" --owner "JEEP review" --state working --req "What must be true"
python board.py set jeep "Task name" --by "JEEP review" --state blocked --on "Radio USB" --note "Needs its trace file"
python board.py set jeep "Task name" --by "JEEP review" --state done --note "commit abc1234; test log path; requirement 1 met"
python board.py verify jeep "Task name" --by "Another session" --note "What you checked"
python board.py wait "Short action for the owner" --by "JEEP lead" --when now --note "Why, and what it unblocks"
python board.py wait "Same wording as before" --by "JEEP lead" --close "Owner's words, or why it no longer applies"
```
`--when`: `now` they can do it today; `later` not possible yet; `warning` something they must not do.

### Who
- Each session updates its own tasks. A lead keeps the whole project right, including workers that cannot run the tool.
- Only leads and oversight add owner items. Write them as one plain action, with no codes or hashes in the first line.
- Only oversight changes `board.py`, this file, the page or the checks, and only when the owner asks. A new project is added the same way.

### Writing notes
Plain words, one or two sentences: where it stands, then what is next. Say what was not tested. Never put passwords, keys, VINs, addresses or other private data on the board.

### If something looks wrong
A refused command, a missing row or an audit message: stop and tell your lead or oversight. Do not work around it.

Project headers (the line beside each project name): `python board.py gate PROJECT "text" --by "YOU"`. Leads and oversight only. Added Dec 25 at the owner's word ("Add it"). Keep the header true when a pause, resume or go/no-go changes.

- Mac work (owner, Dec 26): only work that absolutely cannot be done on the PC is done on the Mac. PC leads keep or take back the rest.

- THE BOARD IS PUBLIC (owner, Dec 26). Every entry is world-readable: no keys, certificates, account details, VINs, serials, names, emails, addresses, local paths or passwords. Status only.
