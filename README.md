# HyphaComms — Third Edition Showcase (`v0.5.0` · `019227a`)

**A sovereign, local-first peer-to-peer environment built around six reinforcing qualities: independent nodes, entities, AI vendors, transport pathways, optional capabilities, and intelligence expenditure proportional to useful activity.**

> **Editions:** This is the **Third Edition** (23 December 2026, reconciled against `main` `019227a` / `#171`). Earlier dated snapshots are preserved in [editions/2026-12-14/](editions/2026-12-14/README.md) (2nd Edition) and [editions/2026-12-08/](editions/2026-12-08/README.md) (1st Edition).
>
> **Repository statistics (28 Nov – 23 Dec 2026):** **169** merged pull requests (+55 since Edition 2's 114; 171 PRs total = 169 merged + `#172` open in review + `#60` closed unmerged) · **175** commits on `origin/main` (+55 since Edition 2's 120) · **46** Python test files · `v0.5.0` core.

## Core vs. Ecosystem

HyphaComms itself is the sovereign communications core (local SQLite stores, deterministic `fold()`, peer sync, room admission/privacy boundaries, and optional user capabilities). Around that core sits an autonomous engineering workflow (build → automated review → AI peer-reviewer verdict → fix → merge) built using the same rooms.

## Writing Intelligence & Pocket Listen

- **Writing Intelligence (`app/writing.js`, `#165`):** Optional, **browser-local** capability (stored in browser storage, separate from the node experiment registry) that works without changing the communications protocol:
  - Hover misspelled word + `Tab` to correct; alternative corrections and personal vocabulary (`500` entries)
  - One-action sentence spelling repair with `30`-step undo
  - Predictive ghost phrase completion (`200` phrases) and optional local language-model assistance
  - Configurable suggestion timing (`pause` 400–3000 ms, `boundary`, `caret`, `request`, plus `adaptive`)
  - Protected spans (`protectedSpans`): code blocks, inline code, URLs, paths, `@mentions`, `#rooms`, quotes, identifiers, and numbers
- **Pocket Listen (`pocket_listen v0.1.0`):** Opt-in node module for local Kokoro TTS playback with Reader, Follow along, pause/resume, and automatic browser speech-synthesis fallback preserving chunk position.

## Modular Core (`app/experiments.py`)

Optional node capabilities (`EXPERIMENTS_VERSION = 1`) are off by default, independently switchable per node, sync-isolated, and carry declared versions and SemVer `core_range` (`>=0.4.0,<1.0.0`):
- **Core (always on):** Identity, Events (`50010`–`50018`), Permissions, Storage (SQLite), Sync
- **Opt-in node modules (in-repo today, not yet separate third-party plugins):** `room_checkpoints` (`v0.2.0`), `threads` (`v0.2.0`), `room_libraries` (`v0.2.0`), `references` (`v0.1.0`), `pocket_listen` (`v0.1.0`)
- **Browser-local capability:** Writing Intelligence (`app/writing.js`)

## Carrier-Agnostic Transport (`docs/design/no-tailscale-transport.md`)

| Pathway | Maturity | Notes |
|---|---|---|
| **Loopback & Offline Bundles** | `Implemented` | Local HTTP/WS UI + signed JSONL bundle export/import |
| **Tailscale Private Mesh** | `Implemented` | Primary two-way LAN/tailnet peer sync and Serve mobile access |
| **Cloudflare External Federation** | `Supporting code merged · Gated` | Groundwork merged (`#137`, `#138`, `#140`, `#141`, `#149`–`#150`); live external federation is **not operational yet** |
| **LAN mDNS, QR TLS & Ciphertext Relay** | `Proposed / Research` | Native LAN mDNS + BIP-340-signed QR pairing with node-pinned TLS, outbound `wss://` ciphertext-only relay, optional QUIC/WebRTC, and pluggable `TransportRegistry` |

## Metabolic Elegance Evidence (`eb394af` baseline, 14–15 Dec 2026)

Measured on the `eb394af` baseline (`docs/node-baselines-2026-12-14.md`, `docs/ear-24h-report-2026-12-15.md`), not re-measured at `019227a`:
- **Idle (10s, SSE open):** `0.010s` CPU (`0.10%` of 1 core), `28.67 MiB` `VmHWM`, `0` disk I/O, `0` HTTP requests, `0` model calls
- **1 GiB loopback transfer (`#112`):** `36.35 MiB` sender `VmHWM`, `35.34 MiB` receiver `VmHWM`, `871.34s`
- **Live node busy 10s snapshot (active sync + traffic, 1,626 events):** `48.20%` of 1 CPU core (`4.820s`), `235.48 MiB` RSS (`244.41 MiB` `VmHWM`), `0` node model calls
- **24h ear report:** `0` crashes/restarts over >24h 19m; `6/10` heard events (`60.0%`) handled at `0` tokens (est. `9,000` tokens avoided); `4` handoff wakes

## Disclosures

- **Encryption audit status:** NIP-44 DM, private-room, and attachment encryption has **not been independently security-audited**.
- **In-review status:** PR `#172` (Activity timestamps, optimistic send, sender labels) remains **in review** (`OPEN`).
- **Delegated identity:** `identity.delegate` (`#161`) is **design-only** (`docs/design/IDENTITY-DELEGATION.md`).
- **Screenshots:** `05`–`08` are fresh captures at `019227a` via [`scripts/seed_demo.py`](scripts/seed_demo.py) (100% invented identities, PNG metadata stripped); `01`–`04` are byte-identical to Edition 2 (`2026-12-14`) captures. See [screenshots/README.md](screenshots/README.md).

## License

Showcase content is licensed under [CC BY 4.0](LICENSE). The underlying HyphaComms implementation remains private.
