# Naming canon — one name per thing

Fleet-wide layer (see [`Standards.md`](Standards.md)). Written 2026-09-08
after a run of incidents traced to name confusion — a session on the AMI
box tore down `srvhome` because it couldn't tell "the AMI box page" from
"the BdRAMAssist app", and the Ecosystem page drifted because nobody knew
which of five names for a box was the real one.

## The rule

Every box and every project has **exactly one canonical name** and **one
short handle**. Everything else is an alias. In new writing — docs,
request files, commit messages, `_Requests/` titles, code comments — use
the **canonical name** (or the handle where brevity matters, e.g. a table
header or a chat sentence). **Never use an alias in new writing.** If you
see an alias in existing text you're editing, fix it.

Repository directory names and GitHub repo names do **not** change —
`~/projects/BdRDev`, `github.com/bDotRad/BdRDev` stay as they are.
Renaming those (plus SSH keys and systemd units) is a separate, deferred
piece of work. This doc is about what to *call* things in prose and data.

## Boxes

| handle | canonical | machine hostname | LAN | tailnet | aliases — DO NOT use |
|---|---|---|---|---|---|
| `DEV` | `BdRPiSrvDev` | `bdrpisrvdev` | `10.10.11.10` | `bdrpisrvdev.tail0ed3f6.ts.net` / `100.116.147.74` | BdRDev *(as a host)*, BdRVSrvDev, BdRSrvDev, "the dev box", `bdrdev.local` |
| `AMI` | `BdRPiSrvAMI` | `BdRPiSrvAMI` | `10.10.11.11` | `bdrpisrvami.tail0ed3f6.ts.net` / `100.86.25.88` | BdRPiAMI *(SSH alias only — see note)*, BdRSrvAMI, PlanBdRadServer, "the Pi", `bdrpiami.local` |
| `RATSNEST` | `BdRPiSrvRatsNest` | `BdRPiSrvRatsNest` | `10.10.10.10` | `bdrpisrvratsnest.tail0ed3f6.ts.net` / `100.73.131.60` | `DUNGEON`, BdRPiSrvDungeon, BdRSrvDungeon *(renamed 2026-09-27)*, `BdRpi` |
| `BIRD` | `BdRBirdDetector` | `bdrbirddetector` | `192.168.1.187` | *(not on tailnet)* | BdRadBirdDetector, "the bird pi" |
| `RNA` | `BdRNA` | `ratsnest` | `10.10.10.100` | *(not on tailnet)* | `HA` *(handle until 2026-11-14)*, `RatsNest` *(handle until 2026-09-27; "RatsNest" now means the `RATSNEST` Pi)*, "the HA Green" — Home Assistant Green, **RNA = Rats Nest Automation**, the home-automation hub |

The `RATSNEST` box used to be `DUNGEON`. "The Dungeon" is now just the
room the `BdRDungeon` project works in, not a box. Its config repo
was renamed `BdRPiSrvDungeon` → `BdRPiSrvRatsNest` on 2026-10-11 (GitHub +
checkouts; the old GitHub URL redirects). DEV's SSH alias is now `BdRPiSrvRatsNest`
(renamed 2026-10-11; `BdRPiDungeon` still works as a fallback — don't use
it in new writing). The key `bdrdev_to_bdrpidungeonserver`, and the deploy keys / GitHub host
aliases named `*bdrpisrvdungeon*` keep their old names for now (labels
only). Renaming them is separate, deferred work, like any key rename
(see above).

`BdRPiAMI` survives in exactly two places for historical reasons and
nowhere else: the `~/.ssh/config` alias on DEV (`ssh BdRPiAMI`) and the
directory name `~/projects/BdRPiAMI/` on the AMI box. Don't propagate it.

## Projects

Canonical = the repo directory name. Handle is for tables and prose.

| handle | canonical repo | what it is | runs on |
|---|---|---|---|
| `DEV` | `BdRDev` | fleet dashboard + round-robin scheduler + this `_Instructions/` standards layer | `DEV` |
| `AMAssist` | `BdRAMAssist` | bulk asset-management data prep, feeds PlanBdR | `AMI` |
| `PlanBdR` | `PlanBdRad` | preventative-maintenance plan generator | `AMI` |
| `Dungeon` | `BdRDungeon` | circuits and testing in "the Dungeon" — hub that talks to ESP32 field devices | `RATSNEST` *(planned)* |
| `BdRatsNest` | `BdRatsNest` | Pi-hosted Shelly controller — **home automation being decommissioned (2026-11-14)**, replaced by `RNA`; the project is to become an experiments project (likely folded into / renamed like `BdRDungeon`) | `RATSNEST` |
| `RNA` | `BdRNA` | **Rats Nest Automation** — everything to do with the Home Assistant Green: integrations, automations, dashboards, device inventory. Driven over the HA API | `RNA` |
| `Bird` | `BdRBirdDetector` | distributed acoustic bird detection / localization | `BIRD` |
| `WebGUI` | `BdRWebGUIDev` | one-page web-GUI sandbox, dev only | `DEV` |
| `Apps` | `BdRapps` | static web apps shared with other people (BdRdraw, carry-panel-demo, …; BdRbowtie archived), `https://apps.bdotrad.me` | Firebase `bdotrad-for-the-ppl` *(no fleet box)* |
| `HIW` | `BdRHowIThinkItWorks` | How I Think It Works — public topic site, suggest/inbox, AI Skool, `https://howithinkitworks.bdotrad.me` | Firebase `bdotrad-for-the-ppl` *(no fleet box)* |
| `Stuff` | `BdRStuff` | linked, searchable front end to the Drop → BdRNotes library, `https://stuff.bdotrad.me`; its Wiki (topic articles) `https://wiki.bdotrad.me` | Firebase `bdotrad-for-me` *(no fleet box)* |
| `Notes` | `BdRNotes` | Brad's private notes inbox + library: worker on `RATSNEST`, Drop upload page `https://drop.bdotrad.me` | `RATSNEST` + Firebase `bdotrad-for-me` |
| `AMI-cfg` | `BdRPiSrvAMI` | server-config repo for the AMI box (nginx / TLS / provisioning) + **the canonical home of `srvhome`** (`srvhome/`) | `AMI` (pull-only) |
| `RatsNest-cfg` | `BdRPiSrvRatsNest` | server-config repo for the RATSNEST box (nginx / TLS / tailscale / provisioning) + its `srvhome` landing page; was `BdRPiSrvDungeon` until 2026-10-11 | `RATSNEST` (pull-only) |
| `DEV-cfg` | `BdRVSrvDev` | server-config repo for the DEV box (nginx / TLS / tailnet front door / CloudCLI) | `DEV` |
| `ImpSys` | `BdRImpSys` | improvement-tracking system — worker `impsys.service` on `AMI` + online interface **MakeGood** `https://makegood.bdotrad.me` | `AMI` + Firebase `bdotrad-for-me` |
| `Gifts` | `BdRGifts` | gift tracker (ideas, bought gifts, who paid) `https://gifts.bdotrad.me` | Firebase `bdotrad-for-me` |
| `Calc` | `BdRCalc` | library of calculators (tapered hole, …) `https://calc.bdotrad.me` | Firebase `bdotrad-for-the-ppl` *(no fleet box)* |
| `Build` | `BdRBuild` | maker build tracker `https://build.bdotrad.me` | Firebase `bdotrad-for-the-ppl` *(no fleet box)* |
| `Me` | `BdRMe` | front page of every hosted site `https://me.bdotrad.me` | Firebase `bdotrad-for-me` *(no fleet box)* |
| `Pass` | `BdRPass` | slow KDF page (secret + input → key) `https://pass.bdotrad.me` | Firebase `bdotrad-for-me` *(no fleet box)* |
| `RoomDemo` | `BdRRoomDemo` | a mate's control room demolition tracker `https://roomdemo.bdotrad.me` | Firebase `bdotrad-for-the-ppl` *(no fleet box)* |
| `Interlock` | `BdRInterlock` | PLC trip/interlock workbook as a web app (devices, report, what-if, Ask); client data, not public | `DEV` |
| `Circuits` | `BdRCircuits` | schematic + 3D circuit planner, parts from JSON / Claude, wire list + BOM `https://circuits.bdotrad.me` (tailnet only) | `RATSNEST` |
| `HaveAGo` | `BdRLetMeHaveAGo` | public wiki of fault finding and repairs `https://letmehaveago.bdotrad.me`; replaced `TobysPieceOfShit` (retired 2026-12-30) | Firebase `bdotrad-for-the-ppl` *(no fleet box)* |
| `AIChat` | `BdRAIChat` | Discord chat bot `T1000`, chat only; separate from the BdRNotes bot | `DEV` |
| `CloudCLI` | *(third-party, no repo)* | `@cloudcli-ai/cloudcli` — Claude Code web UI | `DEV` |

Aliases to never use in new writing: `BdRIS` → `ImpSys`/`BdRImpSys`;
`BdRAMI` → `AMI-cfg`/`BdRPiSrvAMI`; "bdr AM Assist", "Plan BdRad" and the
other `nickname` strings (those are **display-only** labels for the web
pages — never reference them in prose or data lookups).

## Special terms

- **`srvhome`** — the per-box status page served at `/` on an app host
  (currently only `AMI`). Canonical source is the **`BdRPiSrvAMI` repo,
  `srvhome/`** (moved out of `BdRDev/fleet/srvhome/` on 2026-09-11 — the
  AMI box runs it from its own config-repo checkout, not a BdRDev one).
  It is **not an app** and not tied to any one project; it reports on all
  of them. "The AMI box page" = `srvhome` on `AMI`. Do not call it "the
  AMI page", "the main page", or confuse it with `AMAssist`.
- **`/` on a box** — always means the status/control page for that box
  (`DEV` → the BdRDev dashboard, `AMI` → `srvhome`), never an
  application. Apps are only ever at their own hostname/port.
- **ecosystem** — the fleet data (boxes + projects + what runs where),
  stored in the self-hosted Supabase on `DEV` (`fleet_meta`, `servers`,
  `projects`, `project_roles`, `server_software`). `DEV` is the
  ecosystem master. `BdRDev/state/ecosystem.json` is a **read cache
  only** — never the source of truth, never hand-edited.
