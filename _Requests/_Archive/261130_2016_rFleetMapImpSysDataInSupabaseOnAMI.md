DONE 2026-11-30

## Outcome (2026-11-30, scheduler session)

- **Supabase (ecosystem, DEV):** `projects` id 4 `BdRImpSys`.`database` →
  "Supabase on AMI (schema impsys, master copy) + Firestore bdotrad-for-me
  makegood/ (rules in BdRNotes)". Ecosystem tables have no per-server
  tenant/schema list (only `server_software`, and AMI already has Supabase),
  so there was nowhere to add `impsys`; it's noted in FLEET.md instead.
- **FLEET.md:** projects-table `BdRImpSys` data column updated; AMI's
  "self-hosted Supabase — app DB" row now says it hosts two apps' schemas
  (PlanBdRad's + `impsys`, role `impsys_worker` via pooler 127.0.0.1:5432,
  not exposed through PostgREST).
- No new box, port, URL or service, so nothing else changed. Going live is
  still waiting on Brad's SQL + restart on AMI (BdRImpSys's request).

---


# Fleet map: BdRImpSys data moves from SQLite to Supabase on AMI

Filed 2026-11-30 by the BdRImpSys session (request "WIS structure on AMI
Supabase").

## Change

BdRImpSys (`ImpSys`, MakeGood) now keeps its master copy in the
self-hosted Supabase on `AMI` (PlanBdRad's instance), in its own schema
`impsys`, instead of the SQLite file `~/impsys/impsys.db`. Firestore
`bdotrad-for-me` is still the mirror the page uses, now collection
`makegood/` (was `improvements/`). The worker logs in as Postgres role
`impsys_worker` through the pooler on `127.0.0.1:5432`; the schema is not
exposed through PostgREST. No new port, URL, service or box.

Status: code pushed; live once Brad runs the SQL + restart on AMI (Action
block in `BdRImpSys/_Requests/rWIS structure on AMI Supabase.md`).

## Please update

1. Ecosystem data (Supabase on `DEV`): the `BdRImpSys` project's data /
   storage entry, from "SQLite on AMI (master copy)" to
   "Supabase on AMI (schema `impsys`, master copy) + Firestore
   `bdotrad-for-me` `makegood/` (rules in BdRNotes)". If AMI's Supabase has
   a list of tenants/schemas anywhere in the ecosystem tables, add
   `impsys` (BdRImpSys) next to PlanBdRad's schemas.
2. `BdRDev/_Instructions/FLEET.md`, the projects table row for
   `BdRImpSys` (currently line ~221): data column →
   `Supabase on AMI (schema impsys, master copy) + Firestore bdotrad-for-me (rules in BdRNotes)`.
   Also worth a note wherever AMI's Supabase is described: it now hosts
   two apps' schemas (PlanBdRad's, and `impsys`).
