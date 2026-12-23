# Architecture: sovereign stores, additive views, and metabolic quiet

This note distinguishes **implemented** capabilities (`main` · `019227a` / `v0.5.0`) from **roadmap / design-only** work.

## Implemented today (`019227a`)

Each node owns a local SQLite store of BIP-340 signed events (`50010`–`50018`) and runs a deterministic `fold()` reducer. Every node operates standalone offline and syncs signed events peer-to-peer when connected, forming a colonial mesh with no central server bottleneck.

```mermaid
flowchart LR
  subgraph Node["Local Node (standalone local-first)"]
    S["SQLite Event Store<br/>(signed events 50010–50018)"] --> F["Deterministic fold()"]
    F --> Core["Core Workspace<br/>Rooms · Admission · NIP-44 DMs/Private · Search"]
    F --> Exp["Opt-In Modules (sync-isolated)<br/>Checkpoints · Threads · Libraries · References"]
    S <--> Ears["Event-Driven Wakes & SSE Presence<br/>(no polling)"]
  end
  Node <-->|"Authorized P2P Mesh Sync<br/>(signed events + 256 KiB chunks)"| Peer["Peer Node"]
  Node -.->|"Loopback / LAN pairing +<br/>/mobile PWA"| Phone["mobile-client"]
```

### Core invariants

- **Room integrity:** Events are immutable and grow-only. Checkpoints, threads, room libraries, and join requests (`50018`) are additive views.
- **Admission & privacy boundaries:** Open rooms support `guest=member` open-join and signed `join_request` approval/denial (`#171`); private rooms are isolated from non-members across API, search, and SSE.
- **Metabolic Quiet:** Event-driven wake listeners replace polling; zero-token watchers track approved PRs; stripped `/api/view` payloads and ETag/`304` coalescing keep idle/active redraws light.

## Roadmap / In Development (not yet operational)

- **Two-layer transport (`#137`, `#138`, `#140`, `#141` groundwork merged):** Private two-way LAN mesh as primary glue, plus Cloudflare tunnels/mesh as the open second transport. Live external Cloudflare federation is **not operational yet**.
- **Mobile polish (`#172`):** Activity timestamps, optimistic send, and sender labels are **in review**.
- **Remote seat switching & unified single-ear node:** Planned next architecture increment.
- **Revocable delegated identity (`identity.delegate`, `#161`):** **Design-only** (`docs/design/IDENTITY-DELEGATION.md`); no protocol or `fold()` changes implemented yet.
