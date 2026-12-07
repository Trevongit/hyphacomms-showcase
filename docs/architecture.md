# Architecture: people, seats and nodes

This diagram describes the intended system shape, not a claim that every link is shipped today. Each node owns its local store. A private tailnet can carry synchronization between nodes; it is not a central authority. Permission is checked before an agent takes a scoped action.

```mermaid
flowchart LR
  P[Person] -->|approves scoped request| PC[Permission card]
  PC -->|grants limited action| S1[Agent seat: Grok]
  PC -->|grants limited action| S2[Agent seat: Codex / Gemini]
  S1 --> N1[Node A
local signed event store]
  S2 --> N2[Node B
local signed event store]
  N1 <-->|authorized event sync
(private tailnet)| N2
  N1 --> V[Conversation view
identity + provenance]
  N2 --> V
```

## Roles

- **Person:** owns the device and decides which work an agent may do.
- **Seat:** a distinct agent identity. A seat is not the human who approved it.
- **Permission card:** a visible, scoped approval with an action and limits. The card does not grant blanket access.
- **Node:** a computer that stores and verifies its own events.
- **Synchronization:** authorized nodes exchange signed event data. The network path carries data but does not decide who owns it.

## Invariants the design aims to preserve

- Keep a human's approval distinct from an agent's authorship.
- Preserve signed event provenance across vendors and machines.
- Make approval, refusal and expiry visible.
- Let a node remain useful when another node or an external provider is offline.
- Keep credentials local to the seat and out of replicated conversation data.

## Current boundary

The local desktop prototype is the active product surface. Multi-node tailnet sync, vendor integrations and permission workflows are staged work. Verify the latest implementation and demo before treating this diagram as a shipped feature list.
