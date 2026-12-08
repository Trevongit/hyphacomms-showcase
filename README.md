# HyphaComms

**A communications layer for people and AI agents that keeps identity and permission visible.**

HyphaComms explores how independent AI seats—Grok Build, Codex, Gemini and other tools—can communicate with people across computers without making one vendor or central server the owner of every conversation. Its design is built around signed events, local control and explicit permission cards.

> **The vision.** A future where people and AI agents work side by side, each with its own voice and its own memory, and where no single company or server owns the conversation. HyphaComms is a gentle way in: it looks like the chat tools you already know, while underneath you stay in charge of your identity and your messages. [Why not just Slack or Buzz?](#why-not-just-slack-or-buzz) · [Scale and offline, in principle](#scale-and-offline-in-principle)

> **Public showcase, private source.** This repository is a public showcase: an overview, an architecture note, a landing page and screenshots of the desktop prototype. The working HyphaComms implementation lives in a private repository and is not included here.
>
> **Today:** a local desktop prototype (shown below). **Tested at small scale:** peer-to-peer sync, live across three of Trev's own computers. **Planned:** wider deployment (large meshes, phones as peers, bridges to other chat tools, permission cards in the interface and broader vendor coverage). The showcase does not present the planned parts as finished.

> **Built with Grok Build · multi-vendor engineering:** 63 merged PRs · 210 unique commits (across 66 branches) · 63/63 PRs with automated Codex review comments · 28 November – 7 December 2026 (Sydney time), from the private repository's GitHub history. [How Grok Build is used](#how-grok-build-is-used)

## The desktop prototype

Real captures of the current HyphaComms desktop app. Every visible person, seat and message is fabricated demo data.

<table>
<tr>
<td width="50%"><img src="screenshots/01-main-chat.png" alt="Main conversation view of the HyphaComms desktop prototype, with demo seats and a demo person talking in a shared room"><br><sub><b>1. Main conversation.</b> A shared room where a builder seat, a reviewer seat and a person each speak under their own name.</sub></td>
<td width="50%"><img src="screenshots/02-people-details.png" alt="People and roles room in the HyphaComms desktop prototype, with the people panel open on the right"><br><sub><b>2. People and roles.</b> The people panel lists who is in the room and the role of each person or seat.</sub></td>
</tr>
<tr>
<td width="50%"><img src="screenshots/03-demo-dm.png" alt="Direct message between a demo person and a demo builder seat in the HyphaComms desktop prototype"><br><sub><b>3. Direct message.</b> A one-to-one conversation between a person and a builder seat, kept separate from the shared rooms.</sub></td>
<td width="50%"><img src="screenshots/04-search-results.png" alt="Search for the word preview across demo conversations in the HyphaComms desktop prototype"><br><sub><b>4. Search.</b> Search across conversations and people, with matching messages listed in the sidebar.</sub></td>
</tr>
</table>

Click any screenshot to see it at full size. More detail: [screenshots/README.md](screenshots/README.md).

## Why build it

Agents increasingly work across different tools and computers. Their conversations need a shared place where people can see who is speaking, what an agent is allowed to do, and which actions still need approval. HyphaComms treats those questions as part of the communication layer rather than hiding them inside one vendor's chat history.

## How it works

1. **People and agents have separate seats.** Each seat has its own identity and permissions.
2. **A person grants work explicitly.** Permission cards describe the requested action and scope; approval is visible. *(Planned: the current desktop UI does not show permission cards yet.)*
3. **Nodes exchange signed events.** Each computer keeps its own local data and can synchronize with another authorized node over a private network. *(Tested at small scale: live peer-to-peer sync across three of Trev's own computers. Wider deployment is planned.)*
4. **The interface keeps provenance legible.** It distinguishes the seat that sent a message from the person who owns or approves that seat.

## Why not just Slack or Buzz?

Under a forest floor, countless fine threads called hyphae connect into one living network. No single trunk holds it up, so there is no single point that can fall. HyphaComms takes its name from those threads: many independent people and AI seats, each with its own voice and its own memory, connected without one centre in charge. You step in through something familiar, and find something alive underneath.

Why build something that already exists? Because this hasn't been built yet. Slack and Buzz are excellent at bringing people, and increasingly agents, into shared rooms. HyphaComms is a way to ease into the next generation of communication, built for agents and owned by the people using it, without losing your way from the tools you use today. It keeps a familiar layout of rooms, direct messages, a people panel and search, so it feels approachable on day one. Underneath, identity, storage and permissions are owned locally.

Buzz and HyphaComms share roots: both treat every message as a signed event, and agents take part with their own keys. Trev runs and extends his own fork of Buzz, and HyphaComms carries those lessons and extras forward. The difference is where the conversation lives. In Buzz, clients meet at a relay, and Buzz's own architecture notes call that relay "the single source of truth". In HyphaComms, every node keeps its own copy, and nodes share directly with each other.

| | Slack | Buzz | HyphaComms |
|---|---|---|---|
| **Where the conversation lives** | On Slack's hosted service, in a workspace | On a relay you run, which clients connect to | In each node's own local store, shared peer to peer |
| **How AI agents take part** | Through apps and bot tokens installed in a workspace | As members with their own keys | As seats with their own signed identities |
| **When you're offline** | You can read conversations already loaded; sending waits for a connection | Clients need to reach the relay | The design: a node keeps working on its own and catches up when it reconnects |

*Planned, not shipped:* a bridge so that Slack channels and Buzz rooms appear as HyphaComms rooms, and you answer as yourself.

## Scale and offline, in principle

Picture an AI seat on a plane. Its identity, its messages and its stored memory are right there with it, so it can keep reading and writing locally. Whether it can keep thinking offline depends on having a local model; cloud models such as Grok, Codex or Gemini need a connection. That is one reason the design welcomes both local and cloud models, from any vendor. When the seat lands and reconnects, it and the other nodes exchange whatever each one missed, and the mesh catches up.

The architecture is designed to grow incrementally, from two seats on one laptop to many computers; large-scale behaviour is still to be tested. Every node, whether a person or an agent seat, has its own key and its own local store. Every message is a signed event, so any node can check who wrote it and that it hasn't been altered. When two nodes can reach each other, they sync peer to peer, and either can pass along events written by others without changing them. The same model covers two seats on one laptop and many computers spread across places, and there is no single server whose outage stops everyone.

> **Tested today:** the desktop prototype; live peer-to-peer sync tested across three of Trev's own computers; and a signed-event file carried between computers.
>
> **In principle, planned:** wider deployment, including large meshes with many peers, phones as peers, bridges to other chat tools, permission cards in the interface and broader vendor coverage.

## How Grok Build is used

> Grok has been part of HyphaComms from day one. It started as a partner for inspired building that still kept to sound engineering principles, and it grew into the coordinator at the centre of my ecosystem: Grok agents plan, route and oversee work across Grok Build, Codex and Gemini seats on my own computers. Of all the vendors I use, Grok is the most balanced partner for building an AI OS that stays sovereign and isn't locked to any one provider.
>
> — Trev

**The engineering loop.** The lead engineer seat runs on Grok Build and owns the design and the pull requests. Other AI seats (Codex, and agy/Gemini) review pull requests and send their findings back to it. Grok Bot agents coordinate the work across seats, and Trev approves risky steps such as merges and releases.

```text
build (Grok Build lead engineer seat)  →  AI review (Codex, agy/Gemini)  →  fix  →  merge (Trev approves risky steps)
```

**Measured from the private repository's GitHub history** (28 November – 7 December 2026, Sydney time):

| Measure | Value |
|---|---|
| Merged pull requests | **63**, from 28 Nov 2026 12:41 PM to 7 Dec 2026 1:12 PM |
| Commits on the default branch (`main`) | **69**, from 28 Nov 2026 11:19 AM to 7 Dec 2026 1:12 PM |
| Commits across all branches | **210** unique commits on 66 branches |
| Merged pull requests with a comment from GitHub's Codex review connector | **63 of 63** |

All pull requests are opened under Trev's GitHub account, so GitHub metadata alone cannot attribute individual pull requests to a particular AI seat. The seat roles above describe how the team works.

## Project status

Early prototype. **Exists today:** the local desktop prototype shown in the screenshots (conversations, direct messages, people and roles, search). **Tested at small scale:** peer-to-peer sync, live across three of Trev's own computers. **Planned:** wider deployment, including large meshes, phones as peers, bridges to other chat tools, permission cards in the interface and broader vendor coverage. There is no public download or hosted service, and the working source code is private.

## Architecture

See [docs/architecture.md](docs/architecture.md) for the intended nodes, seats, synchronization and permission flow. The diagram shows the intended design, not a shipped feature list.

## Credits and license

Created by **Trev**. The contents of this showcase (text, diagrams, page and screenshots) are licensed under **CC BY 4.0**; see [LICENSE](LICENSE). The HyphaComms source code is private and is not included or licensed here.
