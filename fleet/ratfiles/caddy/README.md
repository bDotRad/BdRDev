# RatFiles Caddy (reverse proxy)

Lives on RatFiles at `~/caddy` (user bdr, docker group, no sudo).
Source of truth is here: `BdRDev/fleet/ratfiles/caddy`; copy with
`scp Caddyfile Dockerfile compose.yaml RatFiles:caddy/`.

- `pics.bdotrad.me`, `ratfiles.tail0ed3f6.ts.net` → Immich `127.0.0.1:2283`
- `home.bdotrad.me` → RNA Home Assistant `10.10.10.100:8123`
- `circuits.bdotrad.me` → BdRCircuits on RATSNEST, `https://bdrpisrvratsnest.tail0ed3f6.ts.net:8442` (added 2026-12-11)

DNS: GoDaddy A records → RatFiles tailnet IP `100.121.68.62`, so these
names work on the tailnet only. Certs: Let's Encrypt via GoDaddy DNS-01
(token in `~/caddy/.env`, mode 600, not in git); renewals are automatic.

Add a site: add a block to `Caddyfile`, copy it over, then
`docker exec caddy caddy reload --config /etc/caddy/Caddyfile`.
