# Architecture: modular core, carrier-agnostic pathways, and metabolic quiet

This note distinguishes **implemented** capabilities (`main` · `019227a` / `v0.5.0`) from **roadmap / design-only** work.

## Modular Core (`019227a`)

Each node owns a local SQLite store of BIP-340 signed events (`50010`–`50018`) and runs a deterministic `fold()` reducer. Optional capabilities in `app/experiments.py` (`EXPERIMENTS_VERSION = 1`) are off by default, independently switchable per node, and sync-isolated (in-repo modules today, not yet separate third-party plugins). Browser-local Writing Intelligence (`app/writing.js`) runs independently in the browser without altering the node registry or protocol.

```mermaid
flowchart TB
  subgraph Core["HyphaComms Core (Always On)"]
    ID["Identity (BIP-340 keys)"] --> EV["Events (50010–50018) & Deterministic fold()"]
    EV --> PERM["Permissions & Room Boundaries (open-join, join_request, NIP-44)"]
    EV --> STORE["SQLite Event Store"]
    STORE <--> SYNC["Carrier-Agnostic Sync"]
  end
  subgraph OptNode["Optional Node Modules (app/experiments.py, opt-in)"]
    CP["room_checkpoints v0.2.0"]
    TH["threads v0.2.0"]
    LIB["room_libraries v0.2.0"]
    REF["references v0.1.0"]
    PL["pocket_listen v0.1.0 (Kokoro TTS)"]
  end
  subgraph OptBrowser["Browser-Local Capability"]
    WI["Writing Intelligence (app/writing.js)"]
  end
  Core -.-> OptNode
  Core -.-> OptBrowser
```

## Carrier-Agnostic Transport (`docs/design/no-tailscale-transport.md`)

- **Implemented:** Loopback UI/sync, offline signed JSONL bundle export/import, and Tailscale private mesh.
- **Supporting code merged / gated:** Cloudflare external federation (`#137`, `#138`, `#140`, `#141`, `#149`–`#150`); live external federation is **not operational yet**.
- **Proposed / Research:** Native LAN mDNS + BIP-340-signed QR pairing with node-pinned TLS, outbound `wss://` ciphertext-only fallback relay, optional direct QUIC/WebRTC, and pluggable `TransportRegistry`.

## Disclosures & Roadmap

- **Encryption audit status:** NIP-44 DM, private-room, and attachment encryption has **not been independently security-audited**.
- **In review:** Mobile polish (`#172`) remains open in review.
- **Design-only:** Revocable `identity.delegate` (`#161`, `docs/design/IDENTITY-DELEGATION.md`).
