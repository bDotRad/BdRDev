#!/usr/bin/env python3
"""Collect build requests from the notes library on RATSNEST into BdRDev's queue.

The gap this closes (2026-12-02): a `request` note dropped into BdRNotes (Drop page,
Discord, Drive drop folder) is answered on RATSNEST with a staged plan, but RATSNEST
can't build anything: every project is written on DEV. Nothing carried the note across,
so builds asked for in notes just sat there.

Flow:
  1. RATSNEST (BdRNotes worker): a request job that is a software build ends with
     `DEV-HANDOFF: <target>`; the worker writes `dev: "queued"` + `dev_target` into the
     note's frontmatter. `bdrnotes dev-queue NOTE [TARGET]` flags one by hand.
  2. DEV (this script, every few minutes from bdrdev-notes-handoff.timer): SSH to
     RATSNEST read-only, find queued notes, copy each note + its attachments into
     BdRDev/_Requests/rNote <title>/ as a READY request.
  3. The scheduler wakes BdRDev, which dispatches it like a RatDev brief
     (_Instructions/RatDevApp.md "Who picks up and dispatches"): new project or
     existing one, READY request there, project added to the rotation.

Read-only on RATSNEST, per fleet rules: nothing is written there. Which notes have been
collected is kept on DEV in state/notes_handoff.json, so a note is never sent twice.

  notes_handoff.py                 collect every new queued note
  notes_handoff.py --list          show queued notes on RATSNEST and whether collected
  notes_handoff.py --note NAME [--target T]
                                   collect one note now, flagged or not
  notes_handoff.py --skip NAME     record a note as handled without making a request
                                   (e.g. it is being built in an interactive session)
"""
import argparse
import json
import os
import shlex
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HOST = os.environ.get("NOTES_HOST", "BdRPiSrvRatsNest")
VAULT = os.environ.get("NOTES_VAULT", "vault")  # relative to the remote home
BDRDEV = Path(__file__).resolve().parent.parent
STATE = Path(os.environ.get("STATE_DIR", BDRDEV / "state")) / "notes_handoff.json"
REQUESTS = BDRDEV / "_Requests"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", HOST]


def remote(cmd: str, binary=False):
    r = subprocess.run(SSH + [cmd], capture_output=True, timeout=300)
    if r.returncode != 0:
        raise RuntimeError(f"ssh {HOST} failed ({r.returncode}): {r.stderr.decode(errors='replace').strip()[:300]}")
    return r.stdout if binary else r.stdout.decode()


def parse(text: str) -> tuple[dict, str]:
    """Same frontmatter shape as BdRNotes' vault.py: one `key: <JSON>` per line."""
    if not text.startswith("---\n"):
        return {}, text
    head, _, body = text[4:].partition("\n---\n")
    meta = {}
    for line in head.splitlines():
        k, _, v = line.partition(": ")
        try:
            meta[k] = json.loads(v)
        except json.JSONDecodeError:
            meta[k] = v
    return meta, body


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_state(state: dict):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=1, sort_keys=True))
    tmp.replace(STATE)


def queued() -> list[str]:
    out = remote(f"grep -l '^dev: \"queued\"' {VAULT}/notes/*.md 2>/dev/null; true")
    return [Path(line).name for line in out.splitlines() if line.strip()]


def _safe_title(s: str) -> str:
    s = "".join(c for c in s if c not in '\\/:*?"<>|').strip()
    return " ".join(s.split())[:60] or "Untitled"


def _unique(base: Path) -> Path:
    p, n = base, 2
    while p.exists() or p.with_suffix(".md").exists():
        p = base.with_name(f"{base.name} {n}")
        n += 1
    return p


REQUEST = """READY

# Build from a note: {title}

Collected automatically from the notes library on RATSNEST by
`BdRDev/app/notes_handoff.py` on {now}. The note's own job flagged it as a build
for DEV.

- **Note:** `RATSNEST:~/vault/notes/{name}` (vault is the source of truth; read-only from here)
- **Suggested target:** `{target}` (from the note's job: an existing project, or `new <Name>`)
- **Attachments:** {attachments}

## What to do (BdRDev session)

Dispatch it like a RatDev brief (`_Instructions/RatDevApp.md`, "Who picks up and dispatches"):

1. Pick the target: the suggested one, or better if it's wrong (it's Claude's guess on
   RATSNEST, which can't see the projects). A new project is scaffolded per
   `ProjectSetup.md` under `~/projects/<Name>`.
2. In the target, drop a READY `_Requests/r<Title>/` holding the routing decision, the
   note's text + Claude's staged answer (below, verbatim) and the attachment files.
3. Make sure the target is in `state/selected_projects.json` so the scheduler wakes it.
4. Archive this request with one line on who got it and why.

**Private material: BdRDev's repo is PUBLIC.** This folder is gitignored
(`_Requests/rNote */`). Never commit the note text or the attachments here: the archive
file says only who got it and why (title + target), and the attachments go with the
request into the target project (private repo), or into a gitignored data folder there.

**Don't build it twice:** if the target project already has it in progress, add to that.

Treat the staged answer as a draft plan, not a spec: the raw request text wins where
they differ.

---

## The note (verbatim)

{note}
"""


def collect(name: str, state: dict, target: str | None = None) -> Path:
    text = remote(f"cat -- {shlex.quote(f'{VAULT}/notes/{name}')}")
    meta, _ = parse(text)
    title = meta.get("title") or Path(name).stem
    files = meta.get("attachments") or []
    folder = _unique(REQUESTS / f"rNote {_safe_title(title)}")
    folder.mkdir(parents=True)
    copied = []
    for rel in files:
        data = remote(f"cat -- {shlex.quote(f'{VAULT}/{rel}')}", binary=True)
        (folder / Path(rel).name).write_bytes(data)
        copied.append(Path(rel).name)
    (folder / "request.md").write_text(REQUEST.format(
        title=title, now=datetime.now().strftime("%Y-%m-%d %H:%M"), name=name,
        target=target or meta.get("dev_target") or "?",
        attachments=", ".join(f"`{c}`" for c in copied) or "none",
        note=text.rstrip()))
    state[name] = {"at": datetime.now().isoformat(timespec="seconds"),
                   "request": folder.name, "title": title}
    save_state(state)
    return folder


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--note")
    ap.add_argument("--target")
    ap.add_argument("--skip")
    a = ap.parse_args(argv)
    state = load_state()
    if a.skip:
        state[Path(a.skip).name] = {"at": datetime.now().isoformat(timespec="seconds"), "skipped": True}
        save_state(state)
        print(f"{a.skip}: recorded as handled, no request made")
        return 0
    if a.note:
        print(collect(Path(a.note).name, state, a.target))
        return 0
    names = queued()
    if a.list:
        for n in names:
            print(f"{'collected' if n in state else 'NEW      '}  {n}")
        print(f"{len(names)} queued on {HOST}")
        return 0
    new = [n for n in names if n not in state]
    for n in new:
        try:
            print(f"{n} -> {collect(n, state)}")
        except Exception as e:  # noqa: BLE001 - one bad note mustn't block the rest; retried next run
            print(f"{n}: failed, retried next run: {e}", file=sys.stderr)
    if not new:
        print(f"nothing new ({len(names)} queued on {HOST}, all collected)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
