# fleet/

Fleet-wide helper scripts that get deployed onto other boxes.

## Moved out

- **`srvhome/`** — the per-box status page served at `/` on `AMI`.
  Canonical source is now the **`BdRPiSrvAMI` repo, `srvhome/`**
  (moved 2026-09-11). The AMI box runs it from its own config-repo
  checkout, so it no longer needs a `BdRDev` checkout. `BdRDev` still
  owns the fleet WebUI standard (`_Instructions/WebUI.md`) it follows.
- **`update.sh`** — the "pull + migrate + rebuild an app" script the
  `srvhome` Pull button drives on `AMI`. Moved to `BdRPiSrvAMI`
  alongside `srvhome/`.

## map_to_drive.sh

Copies the fleet map (`_Instructions/FLEET.md`, `Naming.md`, `Routing.md`,
`SSH.md`) to `~/vault/fleet/` on `RATSNEST`. BdRNotes' `bdrnotes-backup`
timer then copies it to Google Drive (`000 RatsNest/003 RatNotes/fleet/`)
so phone / claude.ai Claude can answer network questions. Added 2026-12-05.

Runs automatically from `.git/hooks/post-commit` whenever a commit touches
one of those files (in the background, never blocks the commit). Git
hooks aren't versioned, so on a fresh clone reinstall it:

```bash
cat > .git/hooks/post-commit <<'HOOK'
#!/usr/bin/env bash
if git diff-tree --no-commit-id --name-only -r HEAD | grep -qE '^_Instructions/(FLEET|Naming|Routing|SSH)\.md$'; then
  (timeout 60 "$(git rev-parse --show-toplevel)/fleet/map_to_drive.sh" >/dev/null 2>&1 &)
fi
exit 0
HOOK
chmod +x .git/hooks/post-commit
```
