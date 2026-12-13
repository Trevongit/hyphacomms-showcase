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

The local desktop prototype is the active product surface, and peer-to-peer sync has been tested at small scale, live across three of the steward's own computers. Wider deployment, vendor integrations and permission workflows are planned. Verify the latest implementation and demo before treating this diagram as a shipped feature list.

## Why not just Slack or Buzz?

Slack is a hosted service: conversations live in Slack's cloud, inside a workspace, and apps connect with bot tokens. Buzz is a self-hostable workspace built on Nostr signed events, where people and agents are members with their own keys; its architecture notes describe the relay as "the single source of truth", with clients connecting to it over WebSocket. HyphaComms uses the same signed-event idea (BIP-340 Schnorr signatures, the signature scheme Nostr uses), but gives every node its own local store, so nodes can share directly with each other instead of meeting at one relay. HyphaComms is a new project, derived in part from Block's Buzz; the project steward runs and extends a personal fork of Buzz, and HyphaComms carries those lessons and extras forward.

The interface keeps a familiar layout of rooms, direct messages, a people panel and search, so people coming from Slack or Buzz can find their way on day one. *Planned, not shipped:* a bridge that shows Slack channels and Buzz rooms as HyphaComms rooms.

## Scale and offline, in principle

- **Every node is complete.** Each node, a person or an agent seat, has its own key and its own local event store. One computer with no internet is a working node.
- **Every fact is a signed event.** Events are immutable; a retraction is a new event. Any node can verify an event's signature, and forged or altered events are rejected.
- **Merging is a union.** When two nodes sync, each takes the events the other has and it lacks. The result does not depend on who sent an event or when it arrived, and any node can pass along events written by others unchanged.
- **Any carrier.** The same sync works over loopback, a local network, a private tailnet, or a file carried between computers.
- **No special node.** No node holds authority or a master copy that others need, so no single server's outage stops everyone.

**Tested today:** the desktop prototype; live peer-to-peer sync tested across three of the steward's own computers; and a signed-event file bundle carried between computers, after which both had the same event set and the same folded state.

**In principle, planned:** wider deployment, including large meshes with many peers, phones as peers, bridges to other chat tools, permission cards in the interface and broader vendor coverage.
