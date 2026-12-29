# FLEET.md — the fleet map

Fleet-wide layer (see [`Standards.md`](Standards.md)). The single place a
session goes to learn **what boxes exist, what runs on each, and how they
reach each other.** Names follow [`Naming.md`](Naming.md).

> **Source of truth:** the self-hosted Supabase on `DEV`
> (`http://127.0.0.1:8000` — `servers`, `projects`, `project_roles`,
> `server_software`, `fleet_meta`). `DEV` is the ecosystem master.
> `BdRDev/state/ecosystem.json` mirrors it as a read cache.
>
> **This file is meant to be generated** from that data (see the
> `rFleetMap` request) so it can't drift. Until the generator lands it is
> maintained by hand — if you change a deployment fact, update Supabase
> **and** this file in the same request (see
> [`Requests.md`](Requests.md) § "Keeping the fleet map current").
>
> Last verified by hand: **2026-09-27** (box formerly `DUNGEON` /
> `BdRPiSrvDungeon` renamed to `RATSNEST` / `BdRPiSrvRatsNest` per Brad;
> OS hostname, mDNS and tailnet name all verified renamed and surviving
> a reboot. 2026-10-11: on a 512 GB NVMe SSD now, tailnet front doors up
> again; a LAN nginx fix is pending on-box — see the `RATSNEST` section. 2026-11-13: `HA` Green revived as the home-automation hub — retirement cancelled; `RATSNEST` now `10.10.10.10` on the UniFi RatsNestAutomation VLAN. 2026-11-14: HA Green renamed `RNA` / `BdRNA` (Rats Nest Automation) with its own project `BdRNA`; `BdRatsNest` home automation being decommissioned).

## Boxes

| handle | canonical | host | LAN | tailnet | Claude? | serves `/` |
|---|---|---|---|---|---|---|
| `DEV` | `BdRPiSrvDev` | Raspberry Pi, Ubuntu Server, 8GB | `10.10.11.10` | `bdrpisrvdev.tail0ed3f6.ts.net` / `100.116.147.74` | yes (scheduler + CloudCLI) | BdRDev dashboard |
| `AMI` | `BdRPiSrvAMI` | Raspberry Pi, 8GB | `10.10.11.11` (DHCP reservation since 2026-11-25; was `10.10.10.20`) | `bdrpisrvami.tail0ed3f6.ts.net` / `100.86.25.88` | yes | `srvhome` |
| `RATSNEST` | `BdRPiSrvRatsNest` | Raspberry Pi 5, Debian 13 (trixie), aarch64 | `10.10.10.10` | `bdrpisrvratsnest.tail0ed3f6.ts.net` / `100.73.131.60` | not yet | `srvhome` (box landing page at `/`; LAN nginx fix pending on-box — see below) |
| `BIRD` | `BdRBirdDetector` | Raspberry Pi, RPi OS Lite, 4GB | `192.168.1.187` | not on tailnet | no | app (`bdrbirddetector.local`) |
| `RNA` | `BdRNA` | Home Assistant Green appliance, Home Assistant OS — **home-automation hub** (was handle `HA` until 2026-11-14) | `10.10.10.100` | `rna.tail0ed3f6.ts.net` / `100.123.42.98` (Tailscale add-on, 2026-11-21) | no | Home Assistant (`10.10.10.100:8123`) |

`DEV` is the **dev host** — every repo is authored here and pushed to
GitHub from here; every other box only pulls.

## What runs where

### `DEV` — `BdRPiSrvDev`

| what | handle | URL(s) | status |
|---|---|---|---|
| BdRDev dashboard + scheduler | `DEV` | `https://bdrpisrvdev.local` · `https://bdrpisrvdev.tail0ed3f6.ts.net` | live — served at `/` |
| CloudCLI (Claude Code web UI) | `CloudCLI` | `http://bdrpisrvdev:3001` (tailnet IP only) | deployed |
| BdRWebGUIDev | `WebGUI` | `http://bdrpisrvdev.local:8430` · `…ts.net:8430` | live |
| BdRInterlock — PLC trip/interlock workbook as a web app (client data, not public) | `Interlock` | `http://127.0.0.1:8460`; planned `https://bdrpisrvdev.tail0ed3f6.ts.net:8446` | built 2026-12-02; service + serve waiting on Brad (`BdRInterlock/_Requests/rServe it.md`) |
| BdRAIChat — Brad's AI (`T1000`) in a Discord chat with Dewald and Dewald's AI, Rocco | `AIChat` | Discord server `BdotRadify`, `#bdotrad-ai-chat` (outbound only, no port) | live 2026-12-15; **user** service `bdraichat` (`systemctl --user`), token in `~/.config/bdr-ai-chat.env` |
| notes → DEV handoff (`app/notes_handoff.py`, timer `bdrdev-notes-handoff`) | — | — | built 2026-12-02; reads `RATSNEST:~/vault` over SSH (read-only), drops READY `_Requests/rNote …/` here; live 2026-12-12 as a **user** timer (`systemctl --user`, linger on; units in `systemd/user/`) |
| self-hosted Supabase — fleet **ecosystem** DB | — | `http://127.0.0.1:8000` | live (this box is ecosystem master) |
| `DEV-cfg` = `BdRVSrvDev` repo | `DEV-cfg` | — | box config only, not a service |

### `AMI` — `BdRPiSrvAMI`

| what | handle | URL(s) | status |
|---|---|---|---|
| `srvhome` — box status page | `srvhome` | `https://bdrpisrvami.local/` | deployed — served at `/`, **not an app** |
| BdRAMAssist | `AMAssist` | `https://bdramassist.local` · `…ts.net:8444` | building |
| PlanBdRad | `PlanBdR` | `https://planbdrad.local` · `…ts.net:8443` | building |
| self-hosted Supabase (Studio + API) — app DB, two apps' schemas: PlanBdRad's + `impsys` (BdRImpSys, role `impsys_worker` via pooler `127.0.0.1:5432`, not exposed through PostgREST) | — | `:8000` / `:8443` studio | live |
| BdRImpSys — worker `impsys.service` (master copy, Claude triage, daily review, backups) | `ImpSys` | front end `https://makegood.bdotrad.me` (Firebase, see below) | building — page live, worker install pending (Brad) |
| `AMI-cfg` = `BdRPiSrvAMI` repo | `AMI-cfg` | — | box config + canonical `srvhome/` source |

`srvhome` runs from the box's own `bDotRad/BdRPiSrvAMI` checkout
(`~/projects/BdRPiAMI/srvhome/`, `127.0.0.1:8610`, nginx `location /`).
Canonical source is the **`BdRPiSrvAMI` repo, `srvhome/`** — moved out of
`BdRDev/fleet/srvhome/` on 2026-09-11 so the AMI box no longer needs a
BdRDev checkout. `BdRDev` still owns the fleet WebUI standard
(`_Instructions/WebUI.md`) that page follows.

### `RATSNEST` — `BdRPiSrvRatsNest`

Provisioned 2026-09-16: Raspberry Pi 5, Debian 13 (trixie), aarch64.
**Renamed 2026-09-27** from `DUNGEON` / `BdRPiSrvDungeon` — it hosts
two projects: `BdRDungeon` (circuits and testing in the Dungeon) and
`BdRatsNest` (Shelly home automation — being decommissioned 2026-11-14, replaced by `RNA`).
OS hostname `BdRPiSrvRatsNest` (was the Imager name `BdRpi`, never
actually `BdRPiSrvDungeon`). **cloud-init gotcha:** Imager's
`/boot/firmware/user-data` sets `hostname:` and cloud-init re-applies it
every boot, which silently undid the first rename. Fixed by changing
that line and adding `/etc/cloud/cloud.cfg.d/99-keep-hostname.cfg`
(`preserve_hostname: true`). On a fresh install, set the name in
Imager. LAN `10.10.10.10` (was `.30` before the 2026-11-10 UniFi move) / `bdrpisrvratsnest.local`, login user `bdr`,
tailnet `bdrpisrvratsnest.tail0ed3f6.ts.net` / `100.73.131.60`. The config
repo followed on 2026-10-11 (`BdRPiSrvDungeon` → `BdRPiSrvRatsNest`, GitHub
+ checkout folder). SSH alias is `BdRPiSrvRatsNest` (was `BdRPiDungeon`, still
accepted). Still old-named, labels only: key `bdrdev_to_bdrpidungeonserver`, and the deploy keys / GitHub host
aliases named `*bdrpisrvdungeon*`.

Boots from a **512 GB NVMe SSD** (added 2026-10; the old SD card is no
longer booted from), 4 GB RAM.

| what | handle | URL(s) | status |
|---|---|---|---|
| `srvhome` — box landing page | `srvhome` | `https://bdrpisrvratsnest.tail0ed3f6.ts.net/` (`tailscale serve` → `127.0.0.1:8610`), `https://bdrpisrvratsnest.local/` (nginx) | live; runs from `~/projects/BdRPiSrvRatsNest/srvhome/`; intro + links to the box's apps above the status tabs |
| BdRatsNest | `BdRatsNest` | `https://bdrpisrvratsnest.tail0ed3f6.ts.net:8441` (`tailscale serve` → `127.0.0.1:8440`), `https://bdratsnest.local/` (nginx) | live, systemd `bdratsnest.service` — **being decommissioned** (2026-11-14, replaced by `RNA`) |
| BdRCircuits — schematic + 3D circuit planner (private, tailnet only) | `Circuits` | `https://circuits.bdotrad.me` (A record → RatFiles `100.121.68.62`, Caddy → RATSNEST `:8442`), `https://bdrpisrvratsnest.tail0ed3f6.ts.net:8442` (`tailscale serve` → `127.0.0.1:8470`) | built 2026-12-11; systemd `bdrcircuits` + serve + RatFiles Caddy block waiting on Brad (`BdRCircuits/_Requests/rBdRCircuits.md`) |

**2026-10-11 (verified on-box):** both tailnet front doors return 200 —
the 2026-09-27 `tailscale serve` breakage is fixed, and the stray
`:8445` → `:8085` mapping is gone. nginx came up on this boot, but its
`0.0.0.0:443` bind still races `tailscale serve` at boot. The fix (listen on
`10.10.10.30` + `127.0.0.1` only, `ip_nonlocal_bind`, site renamed
`bdrpisrvratsnest`, cert renamed `bdrpisrvratsnest.local`) is committed in
the `BdRPiSrvRatsNest` repo. It is **not yet applied on the box**: that is the
Action block in that repo's `_Requests/rRatsNestCleanup.md`, which also
installs the `bdratsnest.local` mDNS alias (doesn't resolve yet).

The `bDotRad/BdRPiSrvRatsNest` config repo mirrors `BdRPiSrvAMI`
(`srvhome/`, nginx, TLS, tailscale, `BdRPiSrvRatsNest-PROVISION.md`).
`BdRDungeon` isn't deployed yet, only its server row is linked.

BdRatsNest controls **real Shelly devices** over Gen2+ RPC (six relay
channels + three Pro EM50 energy meters, verified end-to-end against
the physical hardware) — not a mock/placeholder grid, see the
project's own `CLAUDE.md` Status section (as of 2026-09-16). It's
authored on `DEV` and pulled onto `RATSNEST` via its own read-only
GitHub deploy key `bdrpisrvdungeon_to_bdratsnestgit` (generated on the
`RATSNEST` box itself, registered on the private `bDotRad/BdRatsNest`
repo — a new key, doesn't replace anything).

**TLS revert: deployed.** `BdRatsNest`'s brief in-process TLS
(2026-09-18, reverted in `7cb48de`) is gone from the box. As of
2026-09-27 it runs as `bdratsnest.service` on plain HTTP
`127.0.0.1:8440` (checkout at `3d17cfa`) behind `tailscale serve`
`:8441`. The nginx/LAN side of the `HTTPS.md` migration is still open
in the `BdRPiSrvRatsNest` repo's `_Requests/rRatsNestCleanup.md`.

### `BIRD` — `BdRBirdDetector`

Runs the edge detection pipeline (`edge/` in the `BdRBirdDetector` repo).
Pull-only from GitHub, pushes to Firebase. No Claude Code on the box.
**Unreachable from the rest of the fleet** — foreign subnet
(`192.168.1.0/24`), not on the tailnet.

### `RNA` — `BdRNA`, Home Assistant Green (home-automation hub)

| what | handle | URL(s) | status |
|---|---|---|---|
| Home Assistant — configured by project `BdRNA` | `RNA` | `http://10.10.10.100:8123`, `http://rna.local:8123`, `http://rna:8123` (LAN via UDR7 DNS, and tailnet via MagicDNS), `http://rna.tail0ed3f6.ts.net:8123`, `https://rna.tail0ed3f6.ts.net:8443` (Tailscale Serve), `https://home.bdotrad.me` (via Caddy on RatFiles, tailnet only — see `fleet/ratfiles/caddy`) | live |
| Kitchen TV kiosk dashboard — project `BdRNA` | `RNA` | `http://10.10.10.100:8123/kitchen-tv/calendar` (shown on the kitchen TV, Fully Kiosk at `10.10.10.123`) | live |

A Home Assistant Green appliance running Home Assistant OS — not a Pi
BdRDev provisioned, no Claude Code on the box, no SSH (API only). All
work on it lives in the **`BdRNA`** project (`~/projects/BdRNA` on `DEV`). **On the tailnet since
2026-11-21** (HA's Tailscale add-on, machine `rna`, `100.123.42.98`, key expiry disabled);
also on the LAN at `10.10.10.100` / `rna.local` (hostname renamed from `ratsnest` 2026-11-14).
**Revived 2026-11-13 as the home-automation hub** (Brad: frees up a Pi;
the retirement / hand-to-parents plan is cancelled). Claude drives it over
the HA REST/WebSocket API as HA user `Claude` (admin). Integrations set up
2026-11-13: Shelly ×7 on the RatsNestAutomation VLAN (`10.10.10.41`–`.43`,
`.50`, `.52`, `.53`; Entry/WorkBench `ccba97dd6b80` offline) and UniFi
Network → the UDR7 gateway `RatNetCCP` at `10.10.1.1` via the view-only
local account `Claude`. 2026-11-14: renamed handle `HA` → `RNA`, canonical
`BdRNA` (Rats Nest Automation); `BdRatsNest`'s home automation on `RATSNEST`
is being decommissioned in its favour. Its device hostname `ratsnest` is an alias now; "RatsNest" means the
`RATSNEST` Pi.

### Off-fleet — Firebase Hosting

Nothing here runs on a fleet box. Authored on `DEV`, deployed from `DEV`
(`./publish.sh`, needs Brad's interactive `firebase login`).

**Split 2026-11-22/23** out of the old shared project `bdrapps` (now a
frozen archive: old sites + BdRbowtie's `risks/` data, nothing deleted)
into two Firebase projects. DNS for `bdotrad.me` is at GoDaddy (CNAMEs to
the `*.web.app` names).

**GoDaddy DNS access (Brad, 2026-12-11): sessions on `DEV` manage
`bdotrad.me` records themselves** through the GoDaddy API. Don't hand Brad a
"add this DNS record" Action. Credentials are in `~/.config/godaddy.env` on
DEV (mode 600, `GODADDY_TOKEN`, sent as `Authorization: Bearer
$GODADDY_TOKEN`, `https://api.godaddy.com/v1/domains/bdotrad.me/records`).
Never echo, log or commit it. Read the existing records first, change only the
one name you need (PUT `/records/{type}/{name}`, never a bulk PUT of the whole
zone), and record what you changed in the request. Private names = an A record
to a tailnet `100.x` address. *2026-12-11 (BdRCircuits):* the token is a
PAT: `sso-key` returns **401**, `Bearer` works (same as the RatFiles Caddy
patch). Used to add `circuits` → `100.121.68.62`. A name needing HTTPS on a
custom domain points at **RatFiles** (its Caddy holds the DNS-01 certs), not
at the app's own box: `tailscale serve` only has the `*.ts.net` cert.

**Hosting standard (Brad, 2026-12-03).** Every public site lives entirely
on Firebase in `bdotrad-for-the-ppl`: Hosting for the pages, Firestore for
data, Firebase Storage for files (photos, uploads). No fleet box and no
Google Drive behind a public site. New public apps are built this way from
the start; existing ones move to it when next touched (e.g. BdRBuild photos,
now data URLs inside Firestore docs, go to Storage).
Private data stays on Google Drive for now, and is expected to move to the
NAS (`BdRHomeStore` brief) once it is installed.
*Gap as of 2026-12-03:* `bdotrad-for-the-ppl` is on the free Spark plan
(no billing) and Storage is not enabled. Storage buckets and Cloud Functions
both need the Blaze plan, so Brad must upgrade the project before any
public site can use file storage or server-side code.

| Firebase project | for | Firestore rules owned by |
|---|---|---|
| `bdotrad-for-the-ppl` | public facing: Apps, HowIThinkItWorks, Calc, Build, Let Me Have a Go; also RoomDemo (sign-in, Brad + invited members only) | `BdRapps` |
| `bdotrad-for-me` | private (Brad's Google account only): Drop, Stuff (+ its Wiki), ImpSys (MakeGood), Gifts; also Me and Pass (static, no auth) | `BdRNotes` |

| what | handle | URL(s) | status |
|---|---|---|---|
| BdRapps — static web apps (BdRdraw, carry-panel-demo, …; BdRbowtie archived) | `Apps` | `https://apps.bdotrad.me` (site `bdotrad-apps` in `bdotrad-for-the-ppl`) | live |
| BdRHowIThinkItWorks — topic site + suggest/inbox + AI Skool | `HIW` | `https://howithinkitworks.bdotrad.me` (site `bdotrad-howithinkitworks` in `bdotrad-for-the-ppl`) | live |
| BdRStuff — linked, searchable pages over BdRNotes' `notes/` | `Stuff` | `https://stuff.bdotrad.me` (site `bdotrad-stuff` in `bdotrad-for-me`) | live |
| BdRStuff's Wiki — one clean article per topic, links into Stuff (same repo + `public/`, Hosting target `wiki`) | `Stuff` | `https://wiki.bdotrad.me` (site `bdotrad-wiki` in `bdotrad-for-me`; also `bdotrad-wiki.web.app`) | deployed 2026-12-02; custom domain + Auth authorized domain waiting on Brad |
| BdRImpSys — MakeGood improvement tracker | `ImpSys` | `https://makegood.bdotrad.me` (site `bdotrad-makegood` in `bdotrad-for-me`; also `bdotrad-makegood.web.app`) | live (custom domain confirmed 2026-11-30) |
| BdRGifts — gift ideas, bought gifts, who paid | `Gifts` | `https://gifts.bdotrad.me` (site `bdotrad-gifts` in `bdotrad-for-me`; also `bdotrad-gifts.web.app`) | live (2026-11-28) |
| BdRCalc — library of calculators (tapered hole, …) | `Calc` | `https://calc.bdotrad.me` (site `bdotrad-calc` in `bdotrad-for-the-ppl`; also `bdotrad-calc.web.app`) | live (custom domain 2026-12-01) |
| BdRBuild — maker build tracker (phases, parts, vendor prices, carts, budget, timeline) | `Build` | `https://build.bdotrad.me` (site `bdotrad-build` in `bdotrad-for-the-ppl`; also `bdotrad-build.web.app`) | live (custom domain 2026-12-03); app built to brief step 7, waiting on BdRapps Firestore rules |
| BdRRoomDemo — a mate's control room demolition + makeover tracker (Item → Problems → Solutions, after MakeGood) | `RoomDemo` | `https://roomdemo.bdotrad.me` (site `bdotrad-roomdemo` in `bdotrad-for-the-ppl`; also `bdotrad-roomdemo.web.app`) | live (custom domain + Auth authorized domain 2026-12-10) |
| BdRLetMeHaveAGo — public wiki of fault finding and repairs, to share with others | `HaveAGo` | `https://letmehaveago.bdotrad.me` (site `bdotrad-letmehaveago` in `bdotrad-for-the-ppl`; also `bdotrad-letmehaveago.web.app`) | live (2026-12-30) |
| BdRMe — front page, one tile per hosted site (`.bdotrad.me` + `*.web.app` addresses) | `Me` | `https://me.bdotrad.me` (site `bdotrad-me` in `bdotrad-for-me`; also `bdotrad-me.web.app`) | live (custom domain 2026-12-01) |
| BdRPass — slow KDF page (Argon2id / scrypt / PBKDF2, all in-browser) | `Pass` | `https://pass.bdotrad.me` (site `bdotrad-pass` in `bdotrad-for-me`; also `bdotrad-pass.web.app`) | live (custom domain 2026-12-09) |
| Drop — BdRNotes' upload page (source `BdRNotes/web/drop`) | `Notes` | `https://drop.bdotrad.me` (site `bdotrad-drop` in `bdotrad-for-me`) | live (cert provisioning 2026-11-23) |

The BdRNotes worker (ingest, summarise, Discord bot) runs on `RATSNEST`
as systemd `bdrnotes`, writing to `bdotrad-for-me`. A `request` note that is a
software build is flagged `dev: "queued"` there and collected by `DEV`'s
`app/notes_handoff.py` into BdRDev's `_Requests/` (2026-12-02).

In Supabase these rows have `runs_on_server_id = NULL` (no box) and the
public URL in `local_url`, since the schema has no column for an
off-fleet/public URL.

## SSH matrix

| from → to | command | headless? | notes |
|---|---|---|---|
| `DEV` → `AMI` | `ssh BdRPiAMI` (`bdr@10.10.11.11`, `HostKeyAlias 10.10.10.20`) | ✅ yes | LAN key `bdrdev_to_bdrpiamiserver`. Use the LAN alias/IP, **not** the `*.ts.net` name. |
| `DEV` → `RATSNEST` | `ssh BdRPiSrvRatsNest` (`bdr@10.10.10.10`) | ✅ yes | LAN key `bdrdev_to_bdrpidungeonserver`, same pattern as `AMI`. Use the LAN alias/IP, **not** the `*.ts.net` name. |
| `DEV` → `BIRD` | — | ❌ | no key, foreign subnet, off tailnet |
| `AMI` → anywhere | — | ❌ | `AMI` is a leaf; don't SSH out from it |
| any → `DEV` | `ssh` as `bdr` | — | only one key trusted in `authorized_keys` |
| Tailscale SSH (any `*.ts.net`) | — | ❌ | gated by interactive re-auth — hangs an unattended session forever. See [`SSH.md`](SSH.md). |

**Rule:** an SSH session into another box is for read-only checks and
file copies only. Never start/restart a daemon or run `sudo` remotely —
write an Action block for Brad ([`Requests.md`](Requests.md)).

## Projects → deploy target

| project | handle | authored on | deployed on | GitHub `bDotRad/` | DB |
|---|---|---|---|---|---|
| `BdRDev` | `DEV` | `DEV` | `DEV` | `BdRDev` (DEV pushes **and** pulls) | none |
| `BdRAMAssist` | `AMAssist` | `DEV` | `AMI` (pull) | `BdRAMAssist` | shares PlanBdR's Supabase |
| `PlanBdRad` | `PlanBdR` | `DEV` | `AMI` (pull) | `PlanBdRad` | Supabase on `AMI` |
| `BdRDungeon` | `Dungeon` | `DEV` | `RATSNEST` (planned — server provisioned, app not deployed yet) | `BdRDungeon` | Supabase (planned) |
| `BdRatsNest` | `BdRatsNest` | `DEV` | `RATSNEST` (live — home automation being decommissioned 2026-11-14; to become an experiments project) | `BdRatsNest` | none |
| `BdRNA` | `RNA` | `DEV` | `RNA` (HA Green, configured over the HA API — nothing deployed as code) | *(none yet)* | HA internal |
| `BdRBirdDetector` | `Bird` | `DEV` | `BIRD` (pull) | `BdRBirdDetector` | SQLite on box + Firebase |
| `BdRWebGUIDev` | `WebGUI` | `DEV` | `DEV` | `BdRWebGUIDev` | none |
| `BdRapps` | `Apps` | `DEV` | Firebase Hosting site `bdotrad-apps` in `bdotrad-for-the-ppl` (`./publish.sh` from `DEV`) — no fleet box | `BdRapps` (submodules `BdRdraw`, `BdotRBowTie` — archived) | Firestore `bdotrad-for-the-ppl` (owns its rules) |
| `BdRHowIThinkItWorks` | `HIW` | `DEV` | Firebase Hosting site `bdotrad-howithinkitworks` in `bdotrad-for-the-ppl` (`./publish.sh` from `DEV`) — no fleet box | `BdRHowIThinkItWorks` | Firestore `bdotrad-for-the-ppl` (rules in BdRapps) |
| `BdRStuff` | `Stuff` | `DEV` | Firebase Hosting sites `bdotrad-stuff` + `bdotrad-wiki` (the Wiki) in `bdotrad-for-me` (`./publish.sh` deploys both from `DEV`) — no fleet box | `BdRStuff` | reads Firestore `notes/` in `bdotrad-for-me` (rules in BdRNotes) |
| `BdRNotes` | `Notes` | `DEV` | `RATSNEST` (worker `bdrnotes`, pull) + Firebase Hosting site `bdotrad-drop` in `bdotrad-for-me` (Drop page) | `BdRNotes` *(no remote yet)* | vault `.md` on `RATSNEST` (source of truth) + Firestore `bdotrad-for-me` (owns its rules) |
| `BdRPiSrvAMI` | `AMI-cfg` | `DEV` | `AMI` (pull, as `~/projects/BdRPiAMI/`) | `BdRPiSrvAMI` | SQLite `srvhome.db` |
| `BdRPiSrvRatsNest` | `RatsNest-cfg` | `DEV` | `RATSNEST` (pull) | `BdRPiSrvRatsNest` *(was `BdRPiSrvDungeon` until 2026-10-11)* | none |
| `BdRVSrvDev` | `DEV-cfg` | `DEV` | `DEV` | *(check repo)* | none |
| `BdRImpSys` | `ImpSys` | `DEV` | `AMI` (worker `impsys.service`, pull) + Firebase Hosting site `bdotrad-makegood` in `bdotrad-for-me` (MakeGood) | `BdRImpSys` | Supabase on `AMI` (schema `impsys`, master copy) + Firestore `bdotrad-for-me` `makegood/` (rules in BdRNotes) |
| `BdRGifts` | `Gifts` | `DEV` | Firebase Hosting site `bdotrad-gifts` in `bdotrad-for-me` | `BdRGifts` | Firestore `bdotrad-for-me` `gifts/` (rules in BdRNotes) |
| `BdRCalc` | `Calc` | `DEV` | Firebase Hosting site `bdotrad-calc` in `bdotrad-for-the-ppl` (`./publish.sh` from `DEV`) — no fleet box | `BdRCalc` *(no remote yet)* | none (static) |
| `BdRBuild` | `Build` | `DEV` | Firebase Hosting site `bdotrad-build` in `bdotrad-for-the-ppl` (`./publish.sh` from `DEV`) — no fleet box | `BdRBuild` | Firestore `bdotrad-for-the-ppl` (rules in BdRapps) |
| `BdRRoomDemo` | `RoomDemo` | `DEV` | Firebase Hosting site `bdotrad-roomdemo` in `bdotrad-for-the-ppl` (`./publish.sh` from `DEV`) — no fleet box | `BdRRoomDemo` *(no remote yet)* | Firestore `bdotrad-for-the-ppl` `rd_*` (rules in BdRapps) |
| `BdRMe` | `Me` | `DEV` | Firebase Hosting site `bdotrad-me` in `bdotrad-for-me` (`./publish.sh` from `DEV`) — no fleet box | `BdRMe` | none (static) |
| `BdRPass` | `Pass` | `DEV` | Firebase Hosting site `bdotrad-pass` in `bdotrad-for-me` (`./publish.sh` from `DEV`) — no fleet box | `BdRPass` *(no remote yet)* | none (static) |
| `BdRInterlock` | `Interlock` | `DEV` | `DEV` (port 8460; systemd `bdrinterlock` pending) | `BdRInterlock` (private) | SQLite `data/interlock.db` (gitignored, client data) |
| `BdRCircuits` | `Circuits` | `DEV` | `RATSNEST` (pull; systemd `bdrcircuits`, port 8470) | `BdRCircuits` (private) | JSON files `/home/bdr/data/bdrcircuits` (no DB) |
| `BdRLetMeHaveAGo` | `HaveAGo` | `DEV` | Firebase Hosting site `bdotrad-letmehaveago` in `bdotrad-for-the-ppl` (`./publish.sh` from `DEV`) — no fleet box; user timer `bdrletmehaveago-inbox` on `DEV` collects its Drive inbox | `BdRLetMeHaveAGo` (private) | Firestore `bdotrad-for-the-ppl` `lmh_*` (rules in BdRapps) |
| `BdRAIChat` | `AIChat` | `DEV` | `DEV` (user service `bdraichat`, no port) | `BdRAIChat` (private) | none |

## Known drift to reconcile (2026-09-08)

The Supabase data is behind reality in at least these spots — fix as part
of the next request that touches them:

- `servers` has no column for **what each box serves at `/`** or for the
  **handle** — both are only in this file / `Naming.md` until the
  `rFleetMap` schema change lands.

## Naming note: "RatsNest" (settled 2026-09-27)

- **Box:** `RATSNEST` / `BdRPiSrvRatsNest` — the Pi 5 at `10.10.10.10`
  (formerly `DUNGEON` / `BdRPiSrvDungeon`).
- **Home-automation project:** `BdRNA` (handle `RNA`, Rats Nest Automation)
  since 2026-11-14. `BdRatsNest`'s home automation is being decommissioned.
- **Dungeon circuits/testing project:** `BdRDungeon` — name unchanged,
  lives on the `RATSNEST` box. "The Dungeon" is the room, not a box.
- **Home Assistant Green:** box `RNA` / `BdRNA` (was handle `HA`, before
  that `RatsNest`). Revived 2026-11-13 as the home-automation hub.
