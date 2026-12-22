# Blind-pick counter

A small Cloudflare Worker behind the live blind tests. It keeps one total per design and stores nothing about who picked. IP addresses are used only as a short-lived rate-limit key.

- `GET /motion` returns the totals.
- `POST /motion` with a design's slug as the body adds one. Only the demo site may post.

The page sends a visitor's first pick only, because later picks aren't blind. Clearing browser storage allows another vote, so treat the results as a fun poll, not a study.

```sh
npx wrangler@4 d1 execute taste-test-votes --remote --file schema.sql   # once
npx wrangler@4 deploy
```
