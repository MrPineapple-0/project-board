#!/usr/bin/env python3
"""Shared task board for CIC Deck, Jeep 430N and Drive Log. Standard library only; PC and Mac.

  board.py show [project]
  board.py set PROJECT "task" --by YOU [--owner X] [--state blocked|waiting|working|todo|paused|done|cancelled] [--note ".."] [--req "must be true"]
  board.py verify PROJECT "task" --by CHECKER --note "what you checked"
  board.py wait "what the owner must do" --by YOU [--note ".."] [--close "owner's answer, or why it no longer applies"]
  board.py gate PROJECT "header text" --by YOU   (leads and oversight)
  board.py render [out.html] | check | sync | audit SNAPSHOT.json
Every command gets the latest board from GitHub first; every change is pushed. README.md is the board.
PROJECT is cic, jeep or drivelog. Nothing is ever removed: see RULES.md.
"""
import argparse, contextlib, datetime as dt, html, json, os, pathlib, secrets, subprocess, sys, time
ROOT = pathlib.Path(__file__).resolve().parent
NAMES = {"cic": "CIC Deck", "jeep": "Jeep 430N", "drivelog": "Drive Log"}
STATES = ["blocked", "waiting", "working", "todo", "paused", "done", "cancelled"]
CLOSED = ("done", "cancelled")

def now(): return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
def age(t): return int((dt.datetime.now(dt.timezone.utc) - dt.datetime.strptime(t, "%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc)).total_seconds() // 60)
EVENTS = ROOT / "data" / "events"

def load(n):
    """Frozen starting file plus one file per change, so iCloud cannot overwrite anyone's update."""
    d = json.loads((ROOT / "data" / f"{n}.json").read_text(encoding="utf-8"))
    for f in sorted(EVENTS.glob("*.json")):
        e = json.loads(f.read_text(encoding="utf-8"))
        if e["p"] != n: continue
        d["updated"] = max(d["updated"], e["at"][:16] + "Z")
        if e["kind"] == "gate": d["gate"] = e["gate"]; continue
        if e["kind"] == "wait":
            q = next((q for q in d["waiting"] if q["what"] == e["what"] and not q.get("closed")), None)
            if e.get("close") is not None:
                if q: q.update(closed=e["close"], closed_by=e["by"], closed_at=e["at"])
            elif q: q["note"] = e["note"] or q.get("note", ""); q["when"] = e.get("when") or q.get("when", "now")
            else: d["waiting"].append({"what": e["what"], "note": e["note"], "by": e["by"], "at": e["at"], "when": e.get("when") or "now"})
            continue
        t = next((t for t in d["tasks"] if t["task"].strip().lower() == e["task"].strip().lower()), None)
        if not t: t = {"task": e["task"].strip(), "owner": "", "state": "todo", "note": "", "history": []}; d["tasks"].append(t)
        if e["kind"] == "verify": t["verified"] = {"by": e["by"], "at": e["at"], "how": e["note"]}; continue
        if e.get("state") and e["state"] != t["state"]: t.pop("verified", None)
        for k in ("owner", "state", "note", "on"):
            if e.get(k) is not None: t[k] = e[k]
        for r in e.get("req") or []:
            if r not in t.setdefault("req", []): t["req"].append(r)
        t.setdefault("history", []).append({"at": e["at"], "by": e["by"], "state": t["state"], "owner": t["owner"], "note": e.get("note") or ""})
    return d

def record(p, kind, by, **fields):
    EVENTS.mkdir(exist_ok=True)
    at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    name = f"{at.replace(':', '')}-{secrets.token_hex(3)}.json"
    with open(EVENTS / name, "x", encoding="utf-8") as f: json.dump({"p": p, "kind": kind, "at": at, "by": by, **fields}, f, ensure_ascii=False)

def problems():
    out = []
    for p in NAMES:
        d = load(p)
        if age(d["updated"]) > 45: out.append(f"{NAMES[p]} board not updated for {age(d['updated'])} min")
        for t in d["tasks"]:
            if t["state"] not in CLOSED and not t.get("owner"): out.append(f"{NAMES[p]}: no owner for '{t['task']}'")
    return out

def label(t):
    if t["state"] in ("waiting", "blocked"):
        on = t.get("on", "")
        if on.lower() == "you": return "needs you"
        if on: return f"{t['state']} on {on}"
    if t["state"] == "done" and not t.get("verified"): return "done, unchecked"
    return t["state"].replace("todo", "to do")

def show(which):
    o = load("owner")
    print("WAITING ON OWNER:"); [print(f"  {i}. [{w.get('when', 'now')}] {w['what']}  ({w.get('note','')})") for i, w in enumerate([w for w in o["waiting"] if not w.get("closed")], 1)]
    for p in ([which] if which else NAMES):
        d = load(p); print(f"\n{NAMES[p]} — {d['gate']} — updated {age(d['updated'])} min ago")
        for t in sorted(d["tasks"], key=lambda t: STATES.index(t["state"])):
            print(f"  [{label(t):16}] {t['task']} | {t.get('owner') or 'NO OWNER'} | {t.get('note','')}")
            for r in t.get("req", []): print(f"      must: {r}")
    for x in problems(): print("FLAG", x)

def git(*a):
    # a machine with no git identity still saves: a fallback for this command only, no config is changed
    who = []
    for key, value in (("user.name", "board"), ("user.email", "board@localhost")):
        if not subprocess.run(["git", "-C", str(ROOT), "config", key], capture_output=True).stdout.strip(): who += ["-c", f"{key}={value}"]
    return subprocess.run(["git", "-C", str(ROOT), *who, *a], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)

@contextlib.contextmanager
def lock():
    """Many sessions share one copy on the PC, so only one may change it at a time."""
    path = ROOT / ".git" / "board.lock"
    for _ in range(600):
        try: os.close(os.open(path, os.O_CREAT | os.O_EXCL)); break
        except FileExistsError:
            try:
                if time.time() - path.stat().st_mtime > 300: path.unlink()
            except OSError: pass
            time.sleep(0.5)
    else: sys.exit("REFUSED: another board command holds the lock (RULES.md)")
    try: yield
    finally: path.unlink(missing_ok=True)

def pull():
    git("config", "merge.ours.driver", "true")
    # fetch then rebase: a plain pull breaks when someone else fetches in the same folder at the same moment
    r = git("fetch", "--quiet", "origin")
    if not r.returncode: r = git("rebase", "--quiet", "origin/main")
    if r.returncode:
        git("rebase", "--abort"); print("WARNING: could not get the latest board:", r.stderr.strip()[:300], file=sys.stderr)

def commit(msg, *paths):
    git("add", "--", *paths)
    if git("diff", "--cached", "--quiet").returncode:
        r = git("commit", "--quiet", "-m", msg)
        if r.returncode: sys.exit("NOT SAVED to git: the commit failed, tell oversight. " + r.stderr.strip()[:300])

def publish(msg):
    """A push that is behind is refused by GitHub, so nobody can overwrite anybody: get theirs and try again."""
    commit(msg, "data/events")
    for _ in range(5):
        pull()
        render_md(ROOT / "README.md"); render(ROOT / "index.html"); commit("board view", "README.md", "index.html")
        r = git("push", "--quiet")
        if not r.returncode: return
    print("WARNING: saved here but NOT on GitHub yet. Run: python board.py sync", r.stderr.strip()[:300], file=sys.stderr)

def render_md(out):
    def c(x): return " ".join(str(x).split()).rstrip(".").replace("<", "&lt;").replace("|", "/")
    o = load("owner"); live = [w for w in o["waiting"] if not w.get("closed")]
    t = dt.datetime.now().astimezone()
    L = ["# Project board", "", f"As of {t:%b} {t.day}, {t.hour % 12 or 12}:{t:%M %p}. Made by `board.py`; do not edit this page.", ""]
    for when, title in (("warning", "Warning"), ("now", "Waiting on you now"), ("later", "Yours later, not yet")):
        rows = [w for w in live if w.get("when", "now") == when]
        if not rows and when != "now": continue
        L += [f"## {title}", ""] + ([f"- **{c(w['what'])}**" + (f"<br>{c(w['note'])}" if w.get("note") else "") for w in rows] or ["- Nothing"]) + [""]
    def row(t):
        x = f"- **{c(t['task'])}** — {label(t)} · {c(t.get('owner') or 'no owner')}" + (f"<br>{c(t['note'])}" if t.get("note") else "")
        if t.get("req"): x += "<br>Must: " + "; ".join(map(c, t["req"]))
        if t.get("verified"): x += f"<br>Checked by {c(t['verified']['by'])}: {c(t['verified']['how'])}"
        return x
    def fold(title, rows): return [f"<details><summary>{len(rows)} {title}</summary>", "", *rows, "", "</details>", ""] if rows else []
    for p in NAMES:
        d = load(p); rows = sorted(d["tasks"], key=lambda t: STATES.index(t["state"]))
        L += [f"## {NAMES[p]} — {c(d['gate'])}", ""] + [row(t) for t in rows if t["state"] not in CLOSED] + [""]
        L += fold("done or cancelled", [row(t) for t in rows if t["state"] in CLOSED])
    L += fold("closed items you were asked for", [f"- **{c(w['what'])}**<br>{c(w['closed'])}" for w in o["waiting"] if w.get("closed")])
    pathlib.Path(out).write_bytes("\n".join(L).encode("utf-8"))

def render(out):
    e = html.escape
    def clean(x): return x.strip().rstrip(".")
    def row(t):
        who = e(t.get("owner") or "No owner")
        note = f'<p>{e(clean(t.get("note", "")))}</p>' if t.get("note") else ""
        if t.get("req"): note += f'<details><summary>{len(t["req"])} requirements</summary>' + "".join(f"<p>{e(clean(r))}</p>" for r in t["req"]) + "</details>"
        if t.get("verified"): note += f'<p>Checked by {e(t["verified"]["by"])}: {e(clean(t["verified"]["how"]))}</p>'
        st = t["state"]
        return f'<li class="{st}{" mine" if label(t) == "needs you" else ""}"><div class="h"><b>{e(t["task"])}</b><span class="st">{label(t).capitalize()}</span></div>{note}<p class="who">{who}</p></li>'
    o = load("owner")
    b = []
    item = lambda w: f'<li><b>{e(clean(w["what"]))}</b><p>{e(clean(w.get("note", "")))}</p></li>'
    live = [w for w in o["waiting"] if not w.get("closed")]
    for when, title, tag in (("warning", "Warning", "ul"), ("now", "You can do now", "ol"), ("later", "Yours later, not yet", "ul")):
        rows = [w for w in live if w.get("when", "now") == when]
        if rows: b.append(f'<h2>{title}</h2><{tag} class="{"you" if when == "now" else "warn" if when == "warning" else "later"}">' + "".join(map(item, rows)) + f"</{tag}>")
    if not any(w.get("when", "now") == "now" for w in live): b.insert(0, "<h2>You can do now</h2><ul><li>Nothing</li></ul>")
    shut = [w for w in o["waiting"] if w.get("closed")]
    if shut: b.append(f'<details><summary>{len(shut)} closed</summary><ul>' + "".join(f'<li><b>{e(clean(w["what"]))}</b><p>{e(clean(w["closed"]))}</p></li>' for w in shut) + "</ul></details>")
    flags = o.get("flags", []) + problems()
    if flags: b.append('<h2>Needs attention</h2><ul class="flags">' + "".join(f"<li>{e(clean(f))}</li>" for f in flags) + "</ul>")
    for p in NAMES:
        d = load(p)
        rows = sorted(d["tasks"], key=lambda t: STATES.index(t["state"]))
        opn = [t for t in rows if t["state"] not in CLOSED]; done = [t for t in rows if t["state"] in CLOSED]
        sec = f'<h2>{e(NAMES[p])}<span>{e(d["gate"][0].upper() + d["gate"][1:])}</span></h2><ul>' + "".join(map(row, opn)) + "</ul>"
        if done: sec += f'<details><summary>{len(done)} done or cancelled</summary><ul>' + "".join(map(row, done)) + "</ul></details>"
        b.append(sec)
    t = dt.datetime.now().astimezone()
    asof = f"{t:%b} {t.day}, {t.hour % 12 or 12}:{t:%M %p}"
    page = (ROOT / "page.html").read_text(encoding="utf-8").replace("{{ASOF}}", asof).replace("{{BODY}}", "\n".join(b))
    pathlib.Path(out).write_bytes(page.encode("utf-8")); print("wrote", out)

def stop(msg): sys.exit("REFUSED: " + msg + " (RULES.md)")

def set_task(n):
    d = load(n.project); t = next((t for t in d["tasks"] if t["task"].strip().lower() == n.task.strip().lower()), None)
    if not t:
        if n.state in CLOSED: stop("a new task cannot start as done or cancelled; add it first")
        t = {"task": n.task.strip(), "owner": "", "state": "todo", "note": "", "history": []}; d["tasks"].append(t)
    old, new = t["state"], n.state or t["state"]
    if new != old:
        if new in CLOSED and not (n.note or "").strip(): stop(f"'{new}' needs --note: " + ("why it was cancelled" if new == "cancelled" else "the evidence"))
        if old in CLOSED and not (n.note or "").strip(): stop("reopening needs --note with the reason")
        t.pop("verified", None)
    if old == "cancelled" and new == "done": stop("reopen a cancelled task before finishing it")
    if n.state in ("waiting", "blocked") and not (n.on or t.get("on")): stop(f"'{n.state}' needs --on: who or what it waits for; use --on you for the owner")
    record(n.project, "set", n.by, task=t["task"], owner=n.owner, state=n.state, note=n.note, req=n.req, on=n.on)

def verify(n):
    d = load(n.project); t = next((t for t in d["tasks"] if t["task"].strip().lower() == n.task.strip().lower()), None)
    if not t or t["state"] != "done": stop("only a done task can be verified")
    doers = {t.get("owner", "").lower()} | {h["by"].lower() for h in t.get("history", []) if h["state"] == "done"}
    if n.by.lower() in doers: stop("whoever did the work cannot verify it")
    if not n.note.strip(): stop("say what you checked")
    record(n.project, "verify", n.by, task=t["task"], note=n.note)

def gate(n):
    if not n.text.strip(): stop("the header needs text")
    record(n.project, "gate", n.by, gate=n.text.strip())

def wait(n):
    d = load("owner"); q = next((q for q in d["waiting"] if q["what"] == n.what and not q.get("closed")), None)
    if n.close is not None and (not q or not n.close.strip()): stop("closing needs an open item and a reason")
    record("owner", "wait", n.by, what=n.what, note=n.note, close=n.close, when=n.when)

def audit(path):
    """Compare with what was seen before, kept outside the shared folder."""
    f = pathlib.Path(path); seen = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    cur, bad = {}, []
    for p in NAMES:
        for t in load(p)["tasks"]:
            h = t.get("history", [])
            cur[f"{p}: {t['task']}"] = {"history": h, "req": t.get("req", [])}
            if not h or (h[-1]["state"], h[-1]["owner"]) != (t["state"], t.get("owner", "")): bad.append(f"{p}: '{t['task']}' was edited by hand")
    for w in load("owner")["waiting"]:
        cur[f"owner: {w['what']} @{w.get('at', '')}"] = {"history": [], "req": [], "closed": bool(w.get("closed"))}
    for k, v in seen.items():
        c = cur.get(k)
        if c is None: bad.append(f"REMOVED: {k}")
        elif [h for h in v["history"] if h not in c["history"]]: bad.append(f"history rewritten: {k}")
        elif [r for r in v["req"] if r not in c["req"]]: bad.append(f"requirement removed: {k}")
        elif v.get("closed") and not c.get("closed"): bad.append(f"closed item reopened by hand: {k}")
    for k, v in cur.items():
        if k not in seen: seen[k] = v
        elif not any(k in b for b in bad): seen[k] = v
    f.write_bytes(json.dumps(seen, indent=1).encode("utf-8"))
    print("\n".join(bad) or "audit ok"); sys.exit(1 if bad else 0)

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="c", required=True)
    s.add_parser("show").add_argument("project", nargs="?", choices=NAMES)
    x = s.add_parser("set"); x.add_argument("project", choices=NAMES); x.add_argument("task"); x.add_argument("--by", required=True); x.add_argument("--owner"); x.add_argument("--state", choices=STATES); x.add_argument("--note"); x.add_argument("--req", action="append"); x.add_argument("--on")
    v = s.add_parser("verify"); v.add_argument("project", choices=NAMES); v.add_argument("task"); v.add_argument("--by", required=True); v.add_argument("--note", required=True)
    w = s.add_parser("wait"); w.add_argument("what"); w.add_argument("--by", required=True); w.add_argument("--note", default=""); w.add_argument("--close"); w.add_argument("--when", choices=["now", "later", "warning"])
    g = s.add_parser("gate"); g.add_argument("project", choices=NAMES); g.add_argument("text"); g.add_argument("--by", required=True)
    s.add_parser("render").add_argument("out", nargs="?", default=str(ROOT / "board.html"))
    s.add_parser("check"); s.add_parser("sync"); s.add_parser("audit").add_argument("snapshot")
    n = a.parse_args()
    with lock():
        if n.c in ("set", "verify", "wait", "gate"):
            pull()
            {"set": set_task, "verify": verify, "wait": wait, "gate": gate}[n.c](n)
            publish(f"{n.c} by {n.by}"); return
        if n.c == "sync": publish("sync"); print("synced" if not git("status", "-sb").stdout.split("\n")[0].count("[") else git("status", "-sb").stdout.split("\n")[0]); return
        pull()
        if n.c == "show": show(n.project)
        elif n.c == "render": render(n.out)
        elif n.c == "audit": audit(n.snapshot)
        elif n.c == "check":
            p = problems(); print("\n".join(p) or "board ok"); sys.exit(1 if p else 0)

if __name__ == "__main__": main()
