# Caddy + the GoDaddy DNS module, patched to send our GoDaddy PAT as
# "Authorization: Bearer <token>" (upstream libdns/godaddy sends "sso-key",
# which our token rejects with 401).
FROM caddy:2.10-builder AS builder
RUN apk add --no-cache git \
 && git clone --depth 1 https://github.com/libdns/godaddy /src/libdns-godaddy \
 && sed -i 's/"sso-key "/"Bearer "/g' /src/libdns-godaddy/provider.go \
 && grep -q '"Bearer "' /src/libdns-godaddy/provider.go \
 && ! grep -q 'sso-key' /src/libdns-godaddy/provider.go
RUN xcaddy build \
      --with github.com/caddy-dns/godaddy \
      --replace github.com/libdns/godaddy=/src/libdns-godaddy

FROM caddy:2.10
COPY --from=builder /usr/bin/caddy /usr/bin/caddy
