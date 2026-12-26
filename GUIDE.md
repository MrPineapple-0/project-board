# project-board

The one shared board for CIC Deck, Jeep 430N and Drive Log. `README.md` is the board.

Phone: open github.com/MrPineapple-0/project-board while signed in (browser or the GitHub app).

PC: `C:\Users\Bmick\dlw\board`.

Mac, once:

    gh repo clone MrPineapple-0/project-board ~/project-board
    mkdir -p ~/.claude/skills/project-board
    cp ~/project-board/SKILL.md ~/.claude/skills/project-board/SKILL.md

Then `cd ~/project-board && python3 board.py show`. Commands: `SKILL.md`. Rules: `RULES.md`. Handoff for Codex: `CODEX-KT.md`.

How overwriting is prevented: GitHub refuses a push that is behind, and each change is its own file, so writers merge instead of replacing each other. Do not force-push.
