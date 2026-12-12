DONE 2026-12-12 22:02

Installed by Claude as a user-level timer instead of the sudo Action below (no sudo on DEV; linger is on for bdr). Units: systemd/user/bdrdev-notes-handoff.{service,timer} (system unit minus User=), copied to ~/.config/systemd/user/, enabled --now. First run collected 3 queued notes (KitchenHub v3 correction, Claude edit access, home network diagram); the SB1 replay note was collected by hand just before. Check: systemctl --user list-timers bdrdev-notes-handoff.timer


# Install the notes → DEV handoff timer

From Brad, 2026-12-02 (interactive session): build requests dropped as notes were
answered on RATSNEST and then sat, because nothing carried them to DEV. Closed with
BdRNotes `d2b4380` (the job flags builds `dev: "queued"`) and `app/notes_handoff.py`
here (collects them over SSH into `_Requests/rNote <title>/`). Details:
`_Instructions/RatDevApp.md` ("Briefs from the notes library").

Checked by hand on 2026-12-02: `--list` reaches RATSNEST (0 queued yet). A dry run
into the scratchpad copied a note and its two attachments into a READY request folder.
The interlock note that started this was recorded as handled (`--skip`), because the
interactive session built it straight away (new project `BdRInterlock`).

@@@ --- Action --- @@@

1. Run the collector every 5 minutes on DEV

"Install and start the timer"
sudo cp /home/bdr/projects/BdRDev/systemd/bdrdev-notes-handoff.service /home/bdr/projects/BdRDev/systemd/bdrdev-notes-handoff.timer /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now bdrdev-notes-handoff.timer

"Check it ran"
systemctl list-timers bdrdev-notes-handoff.timer
journalctl -u bdrdev-notes-handoff -n 5 --no-pager

@@@ ------------- @@@

After that (and BdRNotes' Update on RATSNEST, see its own request), the next build
request dropped as a `request` note should show up here as `rNote …` within about
5 minutes of its answer. The scheduler then wakes this project to dispatch it.
