# RatDev — how it works

Local copy of `G:\My Drive\000 RatDev\_Instructions.md`. Brad edits the
Drive copy; if the two disagree, Drive wins — re-sync this one.

Drop a brief in `G:\My Drive\000 RatDev`. A Pi picks it up, a Claude session works on it, and you and Claude talk through two files per project. When the project is finished the whole folder goes to `_Archived`.

## Folder layout

```
000 RatDev/
├─ _Instructions.md           this file
├─ _Archived/                 finished projects (whole folder moves here)
├─ 001 Processing/            one folder per project in progress
│   └─ YYMMDD Name/
│       ├─ YYMMDD Name.md     the brief
│       ├─ Requests.md        questions / requests for info
│       ├─ Actions.md         prompts to run / actions to do
│       └─ (extra files)
└─ YYMMDD Name.md             new briefs get dropped here
```

## File naming

`YYMMDD` + anything + `.md`. The six-digit date at the front is the only rule. The rest is free text and can include spaces.

Example: `261018 BdRFairy.md`

The Pi keys off the leading six digits. Files without them are ignored.

## The flow

1. **Drop.** Put the brief in the RatDev root. First line is `READY` or `NOT READY`. `NOT READY` files are left alone.
2. **Pickup.** The Pi sees a `READY` file starting with `YYMMDD`, creates `001 Processing/<file name without .md>/`, moves the brief into it, and creates empty `Requests.md` and `Actions.md`.
3. **Work.** A Claude session reads the project folder and starts on the brief.
4. **Talk through the files.**
   - Questions or requests for info go in `Requests.md`.
   - Prompts to run, or other actions to take, go in `Actions.md`.
   - Either of us can write in them. Answer inline under the item.
5. **Or talk in the CLI.** Claude can read the files in the CLI and you respond there instead. The files stay the record: Claude updates them either way.
6. **Clean up.** Done items move from `## Open` to `## Completed` (don't delete them). Claude does this as it goes, and you can too.
7. **Archive.** When the project is finished (the brief's "Done when" is met and nothing is left under `## Open` in either file), the entire project folder moves from `001 Processing/` to `_Archived/`.

## Who picks up and dispatches (DEV side)

*Not in the Drive copy; DEV-side detail.*

- **The BdRDev session on `DEV` does pickup and decides who works on
  each brief** (Brad, 2026-10-18). Brad doesn't assign it.
- Dispatch = pick the target project: an existing `~/projects/<X>`, or a
  new one scaffolded per [ProjectSetup.md](ProjectSetup.md). Then drop a
  `READY` `_Requests/r<Title>.md` there holding the decisions made plus
  the verbatim brief, and make sure the project is in
  `state/selected_projects.json`. After that the scheduler wakes it like
  any other request.
- Record the routing decision in `Requests.md` under `## Completed`, so
  Brad can see who got the brief and why.
- **Briefs from the notes library (2026-12-02).** A `request` note dropped into
  BdRNotes (Drop page, Discord, Drive drop folder) that asks for software is
  flagged `dev: "queued"` on `RATSNEST`. `app/notes_handoff.py` (user timer
  `bdrdev-notes-handoff`, every 5 min; `systemctl --user` / `journalctl --user -u
  bdrdev-notes-handoff`, units in `systemd/user/`) collects it over SSH into a READY
  `_Requests/rNote <title>/` here, with the note and its attachments. Dispatch it
  the same way as a RatDev brief. The folder is gitignored, because this repo is
  public: archive a routing line only, never the note text or attachments. Record
  of what's been collected: `state/notes_handoff.json`.
- There's no automatic watcher yet for the Drive folder. Pickup happens when a BdRDev session
  is asked to check the folder, using the claude.ai Google Drive
  connector. The connector only exists in interactive sessions.
- Dispatched so far: `261018 RatsNest Gear Inventory` → new project
  `BdRTech` (RATSNEST host); `261023 BdRBoostLab` → existing `BdRapps`
  (new page, Firebase `Apps`); `261027 BdRNotes` → new project
  `BdRNotes` (RATSNEST host, viewer in the `bdrapps` Firebase project);
  `261105 Filament Dryer` → existing `BdRapps` (new page
  `/filament_dryer/`, simulator-first per Brad 2026-11-06);
  `261115 BdRPropertyLab` → existing `BdRapps` (new page `/property_lab/`);
  `261119 BdRAIGuide` (renamed **BdotRads AI Skool** by Brad) → existing
  `BdRapps` (new page `/ai_skool/`, built from v2 brief + transcript).
  `261121 HowIThinkStuffWorks` → new project `BdRHowIThinkItWorks`
  (howithinkitworks.bdotrad.me, Brad kept that name; main page + topics,
  AI Skool moved in as `/ai_skool/`; BdRapps hands the site over).
  `261203 BdRBuild` (v5) → new project `BdRBuild` (build.bdotrad.me,
  Firebase site `bdotrad-build` in `bdotrad-for-the-ppl`, GitHub private).
  `261204 BdRModelViewer` → existing `BdRapps` (new page `/modelviewer/`,
  static, Three.js vendored); `261204 HowIThinkStuffWorks Topic - Basic
  Electrical Circuits` → existing `BdRHowIThinkItWorks` (new topic page,
  water-circuit sim); `261207 BdRTankLab` (v2) → existing `BdRBuild`
  (new build "N2O Tank Level and Depletion" with Methods / Layout / Tank
  model / Data / Brainstorm tabs; no separate repo).
  `261209 BdRFlowLab` → existing `BdRapps` (new page `/flowlab/`, an app
  first per Brad, kept embeddable so a BdRBuild build can use it later).
  `261211 BdRCircuits` (v3) → new project `BdRCircuits` (RATSNEST,
  tailnet only, circuits.bdotrad.me, not Firebase per Brad; GitHub private).
  `261212 SB1 Belt Feeder Replay` (notes library) → existing `BdRapps`
  (new static CSV-replay page; data stays out of `public/`, deploy only after Brad OKs).
  `261212 BdRKitchenHub v3 correction` (notes library) → done in Drive by BdRDev
  (brief v4 + marker; no build yet, decisions open; build target BdRNA).
  `261212 Private home network diagram` (notes library) → new project `BdRNetMap`
  (tailnet only, static, never public). `261212 Claude edit access under 001 Drop`
  (notes library) → existing `BdRNotes` (append-drops in the drop pipeline).
  `261215 BdRFlowLab PumpTab` → existing `BdRapps` (Pump tab on `/flowlab/`: gear pump sizer).
  `261216 HowIThinkStuffWorks Topic - OSI Layers and Modbus` → existing
  `BdRHowIThinkItWorks` (three new topic pages in a "Basic Networking" group).
  `261219 BdRTrapLab` → existing `BdRBuild` (starter plus Trap calculator / Trap springs
  tabs; built and live 2026-12-20, current brief is v2 in the Drive project folder).
  `261220 BdRBuild seed Kitchen door stop` → existing `BdRBuild` (data only: one build added
  to the live database by the BdRDev session, no code change).
  `261223 BdRIS notes update` → done by the BdRDev session (notes only: Google Doc
  `004 BdRIS/BdRIS Notes` for Claude chat; no `_Requests/` item in `BdRIS`).
  `261223 HowIThinkStuffWorks Topic - VSD Noise on Neutral and Earth` → existing
  `BdRHowIThinkItWorks` (new topic `/vsd_noise/`: single line diagram, N-E ladder line, frequency
  sweep; built and live 2026-12-23 by the BdRDev session).
  `261226 Family TV notice board` (from FrontDoor `001_Inbox`) → existing `BdRNA` (HA card with TV
  and phone modes; built and live 2026-12-26 by the BdRDev session).
  `261229 BdRKeyWake` (Drive `000 RatDev`, first auto-collected by the Drive watcher) →
  existing `BdRBuild` (new build "BdRKeyWake": ESP32/RF smart-key wake finder, same shape as
  BdRTankLab/BdRTrapLab — Methods + coil-tuning model + Data tabs, no separate repo;
  request `rBdRKeyWake.md`).
  `261229 BdRKeyWakeCalc` (Drive `000 RatDev`, companion to BdRKeyWake) → existing
  `BdRapps` (new static page `public/BdRKeyWakeCalc/`: LC coil + UHF antenna calculator,
  client-side only, localStorage presets, no rules change; embeddable so BdRKeyWake's
  Apps tab can iframe it; request `rBdRKeyWakeCalc.md`).
  `261230 Tobys Piece of Shit` (Drive `000 RatDev`) → new project `TobysPieceOfShit`
  (RATSNEST, private), then the same day → `BdRLetMeHaveAGo` instead, a public site on Firebase.

## Requests.md and Actions.md format

Same layout for both.

```markdown
# Requests

## Open
- [ ] Which Pi should this run on?
  - Answer:

## Completed
- [x] What's the supply voltage? (24 V DC, answered 18 Oct)
```

- One checkbox line per item. Use a sub-bullet for the answer or result.
- `Actions.md`: a prompt to run goes in a fenced block under its item. After it's run, tick it and add a one-line result.
- Completed lines can carry a short date.

---

# RatDev app brief — the required format

The format for a new-app brief dropped into **`G:\My Drive\000 RatDev`**.
One brief = one `.md` file = one app. Copy the template below, fill it in,
drop it in the folder.

Fields marked **(required)** must be filled before a session will start
building. Anything else can be `?` and the session will ask or pick a
sensible default.

## Brief rules

- **File name:** `YYMMDD Name.md` (see File naming above). The app's real name goes in the **Name** field inside the brief.
- **Status line:** the first line of the file is `READY` or `NOT READY`.
  `NOT READY` files are left alone.
- **Plain answers.** A sentence or a short list per field is enough. Don't
  write a spec; write what you'd tell someone over coffee.
- **Extra files** (screenshots, sample data, sketches) go in a folder with
  the same name as the brief (without `.md`): `YYMMDD Name/`. It is merged into
  the project folder at pickup.

## Template

```markdown
READY

# <App name>

## Name (required)
The app's name. Follows Naming.md — usually `BdR<Something>`.

## Description (required)
One or two sentences: what it is.

## Problem it's solving (required)
What's annoying / slow / missing today, and who has that problem.

## Who uses it (required)
Just me / family / work / public.

## What it must do (required)
3–7 bullets. The minimum that makes it useful.

-
-
-

## Nice to have
Things that can wait for v2.

## Does it need GitHub? (required)
yes / no. If yes: private or public. Default = yes, private, under bDotRad.

## Where is it hosted? (required)
Pick one:
- `DEV` — BdRPiSrvDev (dev/sandbox only)
- `AMI` — BdRPiSrvAMI (work / asset-management stuff)
- `RATSNEST` — BdRPiSrvRatsNest (home / Dungeon / automation)
- `Apps` — Firebase static hosting (shared with other people, no server)
- local only — runs on my PC, nothing hosted
- not sure

## How is it reached?
LAN only / tailnet / public internet. Default = LAN + tailnet.

## Data
Does it store anything? yes / no. If yes: what, and does it go in
Supabase, a file, or nothing persistent.

## Login / security
None / just me / shared login / per-user accounts.

## Talks to anything else?
Other fleet apps, APIs, devices (ESP32, Shelly), Google Drive, email…

## Looks like
Web page / CLI / phone / no UI. Link or attach a sketch if you have one.
Web UIs follow WebUI.md unless stated here.

## Done when
How you'll know it's finished.

## Notes
Anything else.
```

## What happens next

The session that picks up the brief creates the project under
`~/projects/<AppName>` (the brief's Name field) per [ProjectSetup.md](ProjectSetup.md), copies the
brief's answers into `Description.md` (and `Scope.md` for anything
non-trivial — see [ProjectScope.md](ProjectScope.md)), and adds the app to
the fleet map ([FLEET.md](FLEET.md) / [Naming.md](Naming.md)).
