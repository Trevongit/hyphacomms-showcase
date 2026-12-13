# Architecture: sovereign stores, additive views, and metabolic quiet

This note distinguishes **implemented** system layers (`v0.5.0` / `eb394af`) from **conceptual** future capabilities.

## Implemented architecture (`v0.5.0`)

Each node owns a local SQLite store of BIP-340 signed events and runs a deterministic `fold()` reducer. Opt-in modules (`Experiments`) add views over that store without mutating or deleting raw events, and without breaking sync with nodes that keep a module off.

```mermaid
flowchart LR
  subgraph Node["Local Node (127.0.0.1 UI by default)"]
    S["SQLite Event Store<br/>(immutable signed events)"] --> F["Deterministic fold()"]
    F --> Core["Core Workspace<br/>Rooms · NIP-44 DMs/Private · Search"]
    F --> Exp["Opt-In Experiments (sync-isolated)<br/>Checkpoints · Nested Threads · Libraries · References"]
    S <--> Ears["Event-Driven Ears & SSE Presence<br/>(no 2s polling)"]
  end
  Node <-->|"Authorized P2P Sync<br/>(256 KiB chunks + Merkle verify)"| Peer["Authorized Peer Node"]
  Node -.->|"Loopback pairing +<br/>Negentropy catch-up"| Phone["/mobile PWA (initial slice)"]
```

### Core invariants

- **Room integrity:** Events are immutable and grow-only. Checkpoints, threads, and room libraries are additive views.
- **Sync isolation:** Toggling an Experiment off never alters `EventStore` storage, `fold()`, or peer sync.
- **Metabolic Quiet:** Inactive rooms, seats, and disabled modules cost near-zero CPU and zero AI tokens; presence and ears are event-driven.
- **Loopback-by-default UI:** Node UI binds `127.0.0.1` by default; no unapproved public listeners.

## Conceptual future direction (not yet shipped)

The diagram below illustrates **planned** capabilities—specifically interactive UI permission cards and broader multi-node agent routing—and is kept separate from the implemented architecture above.

```mermaid
flowchart LR
  P["Human Steward"] -->|approves scoped request| PC["Permission Card (Concept)"]
  PC -->|grants bounded action| S1["Grok Build Seat"]
  PC -->|grants bounded action| S2["Codex / Gemini Seat"]
  S1 --> N1["Node A"]
  S2 --> N2["Node B"]
  N1 <-->|"Authorized Peer Sync"| N2
```

- **Room-as-Entity (`Future / Next`):** Per-room living roadmaps and operational summaries consolidated from `room.checkpoint` events.
- **Permission Cards (`Future / Concept`):** Interactive scoped approval cards in the UI.
- **Bridges (`Future / Concept`):** Read/write bridges to Slack and Buzz rooms.
