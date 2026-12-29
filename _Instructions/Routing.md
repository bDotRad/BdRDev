# Routing — "which project handles this?"

How Brad works (2026-12-04): **one new chat per issue, opened in BdRDev, led
with an area word** ("HA: …", "AMI: …", "Build: …"). Close it when the issue
is fixed. The session uses this table to find the project, its sandbox folder,
where it runs and how changes get there, so Brad never has to pick a project
himself.

Facts here are a lookup only: `FLEET.md` / `Naming.md` win if they disagree.

## How to act on a match

1. Find the area word (or the obvious subject) in the table.
2. Read that project's `CLAUDE.md` before touching anything.
3. **Small and clear** (a bug, a one-file fix): do it in that project and
   say which project you changed. Follow its deploy step.
4. **Bigger, or another session may be in there:** write a READY
   `_Requests/r<Title>.md` in that project (Brad's words verbatim + decisions
   made). The scheduler wakes it. Make sure it's in
   `state/selected_projects.json`.
5. **No match:** ask Brad once which area it is, then add the row here.
6. Remote boxes are read-only from DEV (guardrails): no restarts or sudo
   there. Write an Action block for Brad instead.

## Table

| Brad says | Project (sandbox) | Runs on / served from | Changes get there by |
|---|---|---|---|
| **HA**, Home Assistant, RNA, voice, Assist, automations, Shelly, devices at home | `BdRNA` | `RNA` (HA Green, `10.10.10.100`) | HA API from DEV; no code deploy. Access notes: `BdRNA/References/HA-access.md` |
| **Nest**, RatsNest, the RatsNest Pi (box config, srvhome, services on it) | `BdRPiSrvRatsNest` (box config) | `RATSNEST` (`10.10.10.10`) | push from DEV, box pulls. Note: the notes library also lives on this box; a notes question goes to `BdRNotes` (row below) |
| Dungeon, ESP32, circuits, bench testing | `BdRDungeon` | `RATSNEST` (planned) | push, box pulls |
| Gear, inventory, datasheets | `BdRTech` | `RATSNEST` | push, box pulls |
| Notes, Drop, notes library | `BdRNotes` | `RATSNEST` worker + Firebase `bdotrad-for-me` (`drop.bdotrad.me`) | push / `publish.sh` |
| Stuff, Wiki | `BdRStuff` | Firebase `bdotrad-for-me` (`stuff.`, `wiki.bdotrad.me`) | `publish.sh` |
| **AMI**, asset management, work Pi | `BdRPiSrvAMI` (box config, srvhome) | `AMI` (`10.10.11.11`) | push, Brad presses Update on srvhome |
| PlanBdR, PM plans, maintenance plans | `PlanBdRad` | `AMI` | push, AMI pulls |
| AMAssist, FMECA, asset data prep | `BdRAMAssist` | `AMI` | push, AMI pulls |
| ImpSys, MakeGood, improvements (work) | `BdRImpSys` | `AMI` worker + Firebase `bdotrad-for-me` (`makegood.bdotrad.me`) | push / `publish.sh` |
| Interlock, PLC trips | `BdRInterlock` | `DEV` :8460 | local |
| **Build**, build tracker, parts, phases | `BdRBuild` | Firebase `bdotrad-for-the-ppl` (`build.bdotrad.me`) | `publish.sh` |
| **Apps**, small public web tools, model viewer, labs | `BdRapps` | Firebase `bdotrad-for-the-ppl` (`apps.bdotrad.me`); owns that project's Firestore rules | `publish.sh` |
| Calc, calculators | `BdRCalc` | Firebase `bdotrad-for-the-ppl` (`calc.bdotrad.me`) | `publish.sh` |
| HIW, How I Think It Works, AI Skool | `BdRHowIThinkItWorks` | Firebase `bdotrad-for-the-ppl` | `publish.sh` |
| Gifts | `BdRGifts` | Firebase `bdotrad-for-me` | `publish.sh` |
| Me, front page, list of sites | `BdRMe` | Firebase `bdotrad-for-me` (`me.bdotrad.me`) | `publish.sh` |
| Pass, KDF, key derivation, password stretching | `BdRPass` | Firebase `bdotrad-for-me` (`pass.bdotrad.me`) | `publish.sh` |
| RoomDemo, room demo, control room demolition, the mate's makeover | `BdRRoomDemo` | Firebase `bdotrad-for-the-ppl` (`roomdemo.bdotrad.me`); rules block in BdRapps | `publish.sh` |
| Bird, bird detector | `BdRBirdDetector` | `BIRD` (off-tailnet) | push, box pulls |
| Have a go, Let Me Have a Go, Toby, Toby's Piece of Shit | `BdRLetMeHaveAGo` | Firebase `bdotrad-for-the-ppl` (`letmehaveago.bdotrad.me`) | `publish.sh` |
| **DEV**, dashboard, scheduler, fleet, domains, DNS, new project, RatDev brief | `BdRDev` | `DEV` | local; dashboard restart needs Brad |
| WebGUI sandbox | `BdRWebGUIDev` | `DEV` :8430 | local |
| HomeStore, NAS, photos, Immich | none yet (brief `261203 BdRHomeStore`, idea stage) | planned NAS | — |

## Shortcuts and acronyms

What Brad means when he types (or says) these. Read them this way first,
not the everyday meaning. Add new ones as they come up.

| Brad says | Means | Not |
|---|---|---|
| **FB** | Firebase | Facebook |
| **HA** | Home Assistant (the HA Green, project `BdRNA`) | |
| **RNA** | Rats Nest Automation = the HA Green box and `BdRNA` | RNA the molecule |
| **Nest** | the RatsNest Pi (`RATSNEST`) | Google Nest |
| **AMI** | the AMI Pi (`BdRPiSrvAMI`), work / asset-management box | |
| **DEV** | this box, `BdRPiSrvDev` | |
| **b.rad**, "b dot rad" | `bdotrad.me` (e.g. "build.b.rad.me" = `build.bdotrad.me`) | |
| **ppl** / "for the people" | Firebase project `bdotrad-for-the-ppl` (public) | |
| "for me" | Firebase project `bdotrad-for-me` (private, Brad only) | |
| **GD**, Drive | Google Drive | |
| **RatDev** | Drive folder `000 RatDev` where briefs are dropped | |
| **CloudCLI** | the Claude Code web UI on DEV | |
| **srvhome** | each box's landing/server page with the Update button | |
| **WO / PO / OR / OP** | work order / purchase order / requisition / PO line (work, asset management) | |
| **PM** | preventive maintenance in work/AMI context; Project Manager inside BdRBuild | |
| **FMECA** | failure modes, effects and criticality analysis (AMAssist) | |

If a shortcut could mean two things, pick the one that fits the area word
and say which you assumed.

New public sites: Firebase `bdotrad-for-the-ppl` (Hosting + Firestore +
Storage). Private data: Drive, later the NAS. See `FLEET.md`.

Keep this table current: a new project or area adds a row in the same
change that adds it to `FLEET.md`.
