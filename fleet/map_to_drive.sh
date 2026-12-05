#!/usr/bin/env bash
# Copy the fleet map to Google Drive, so phone / claude.ai Claude can read it.
#
# DEV has no rclone, so this copies the map docs into RatsNest's notes vault
# (~/vault/fleet/). BdRNotes' backup timer (`bdrnotes-backup`, every 10 min)
# then copies the whole vault to Drive: `000 RatsNest/003 RatNotes/fleet/`.
# The notes worker ignores vault/fleet/ (it only reads notes/, inbox/,
# topics/, rules/).
#
# Runs from .git/hooks/post-commit when a commit touches one of these files
# (install: see fleet/README.md), or by hand:  fleet/map_to_drive.sh
set -euo pipefail
cd "$(dirname "$0")/.."

HOST=BdRPiSrvRatsNest
DEST=vault/fleet
FILES=(_Instructions/FLEET.md _Instructions/Naming.md _Instructions/Routing.md _Instructions/SSH.md)

stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp "${FILES[@]}" "$stage/"
cat > "$stage/README.md" <<EOF
# Fleet map (copy)

Read-only copy of Brad's fleet map: boxes, IPs, what runs where, how to
reach each one, and which project handles what. Copied from the BdRDev repo
on BdRPiSrvDev on $(date '+%Y-%m-%d %H:%M') (commit $(git rev-parse --short=7 HEAD)).
Don't edit here: the next copy overwrites it.

- FLEET.md: boxes, IPs, hosted apps and URLs, projects, SSH
- Naming.md: the canonical name and short handle for every box and project
- Routing.md: which project handles which area ("HA", "AMI", "Build", ...)
- SSH.md: how the boxes reach each other
EOF

ssh -o BatchMode=yes -o ConnectTimeout=10 "$HOST" "mkdir -p $DEST"
scp -q -o BatchMode=yes -o ConnectTimeout=10 "$stage"/* "$HOST:$DEST/"
echo "fleet map copied to $HOST:~/$DEST (Drive within 10 min)"
