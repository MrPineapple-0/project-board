# Knowledge transfer for Codex (Dec 25, 2026, about 7:20 PM ET)

Give Codex this file. It says where everything is and how to get at it. It goes out of date; the repos are the truth.

## Start here
- Jeep: open Codex in `C:\Users\Bmick\dlw\430n-firmware` and say: "Read AGENTS.md and take over from there."
- Board (who is doing what): `python C:\Users\Bmick\dlw\board\board.py show`

## Access
Repos are under GitHub account `MrPineapple-0`; all are private except the board, which is public. On a new machine, sign in yourself with `gh auth login`. No passwords or keys are in this file.

| What | Repo | PC folder |
|---|---|---|
| Jeep 430N CarPlay | `MrPineapple-0/jeep-430n` (branch `main`) | `C:\Users\Bmick\dlw\430n-firmware` |
| CIC Deck (separate project) | `MrPineapple-0/drive-cic` (code: `pc-integration-source-merge`; records: `lead/coordination`, `docs/lead/`) | `C:\Users\Bmick\dlw\drive-cic` |
| Board and this file | `MrPineapple-0/project-board` (branch `main`) | `C:\Users\Bmick\dlw\board` |

Clone elsewhere: `gh repo clone MrPineapple-0/<name>`

## Not in git (on the PC or Mac only)
- `C:\Users\Bmick\dlw\430n-work\`: Jeep experiments, test builds (decoder `video\cache\`, dongle join `radio\join\`, boot fix `review\bootrepair\`, power and USB models) and anything derived from the maker's firmware. Copy by hand if needed; never commit or share it.
- Factory firmware images (`*.mbi`), dumps and vehicle data: never in git.
- Mac: Apple's CarPlay Simulator and the live CarPlay sender (session "JEEP · MAC · Support"); CIC builds that need the Mac's compiler setup, under `~/Documents/Codex/`.
- Tools on the PC: Git Bash, Python, WSL2 Ubuntu with Docker.

## Jeep reading order
1. `AGENTS.md`
2. `docs/lead/FLASH-GO-NO-GO.md` (the live determination; currently **NO-GO**)
3. `docs/lead/RULES.md`, `GOAL.md`, `REQUIREMENTS.md`, `PLAN.md`
4. `docs/video-decode.md`, `docs/custom-firmware.md`, `docs/emulator-vs-real.md`, `docs/update-and-recovery.md`
5. `docs/lead/STATUS.md` (current as of commit 20f5ca5, 2026-12-26)

## Since AGENTS.md was written
- The owner approved the prevention-based flash checks ("Approve the checks"). Wording only: no flash is approved.
- Owner's direction: "focus less on recovery, more on ensuring no recovery is needed."
- Owner's testing rule: partial tests while working, one full run on the final version only — enforced
  project-wide 2026-12-26 after repeated full-suite re-runs during active fixing wasted time.
- Decoder: use `d1s8` / `d1sr`. `t1s8` fails with real processor caches. **Review of `d1s8`: DONE, no bug
  found (emulator only; cache state and write timing still need a bench radio).** The decoder-to-dongle
  join is being redone on `d1s8`, in progress.
- **Live CarPlay on the emulated screen (7a): owner accepted it as done, Dec 25.** No touch or sound;
  doesn't exercise the radio's own decoder. Closed out.
- **Two different fps numbers, don't conflate them:** ~7 fps is the 7a Mac-bridge demo's own rate (piping
  in already-finished pictures over the network, bottlenecked by this PC's emulator speed under load).
  ~11-11.4 fps is the decoder's own modeled speed (CPU1 decoding H.264 itself, in the cache-aware
  emulator). Neither has been measured on real silicon.
- Git: the owner authorized the loader session to commit/push its own saved work directly as of
  2026-12-26 (previously lead-only, per RULES.md). Both the lead and loader may now commit — same
  scope limits apply (our own docs/source only, per RULES.md's allow-list, never firmware/binaries).

## Open
Rejoin decoder to dongle; power cut at every write stage; pre-write check of every file; verify after
each write; freeze the exact image; sound, microphone, calls, wheel controls, return to the factory
screen (in progress, 4 parallel traces); memory size (needs access to the radio; background research
in progress); real dongle check.

## Rules that do not change with the tool
- No flash, update media, radio or car connection, vehicle message or in-car test without the owner's own yes for that exact action.
- A refused or blocked action is reported and left alone. The boot "blank backup" fix's review record is such a block: ask the owner, do not work around it.
- No one approves their own change. Evidence is labelled static, emulator, bench or car and never upgraded.
- No extracted Apple keys, no vehicle-control messages, no sharing modified firmware.
- A Claude session may still be working in these folders. Check the board and `git status` before editing, and commit only your own files.


## Board rules
Read `RULES.md` next to this file before changing the board. Tasks are never removed, only cancelled with a reason.
