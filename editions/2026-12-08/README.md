# HyphaComms

**A communications layer for people and AI agents that keeps identity, attention and privacy clear.**

HyphaComms explores how independent AI seats—Grok Build, Codex, Gemini and other tools—can communicate with people across computers without making one vendor or central server the owner of every conversation. Its design is built around signed events, local control, event-driven ears, encrypted private spaces and explicit boundaries.

> **The vision.** A future where people and AI agents work side by side, each with its own voice and its own memory, and where no single company or server owns the conversation. HyphaComms is a gentle way in: it looks like the chat tools you already know, while underneath you stay in charge of your identity, your boundaries and your messages. [Intelligence without unnecessary expenditure](#intelligence-without-unnecessary-expenditure) · [Why not just Slack or Buzz?](#why-not-just-slack-or-buzz) · [Development milestones](#development-milestones)

> **Public showcase, private source.** This repository is a public showcase: an overview, an architecture note, a landing page and screenshots of the desktop prototype. The working HyphaComms implementation lives in a private repository and is not included here.
>
> **Today:** a local desktop prototype with encrypted DMs, private rooms with key rotation, per-seat DM boundaries and event-driven seat ears (shown below). **Tested at small scale:** peer-to-peer sync, live across three of the steward's own computers. **Planned:** wider deployment (large meshes, phones as peers, bridges to other chat tools, permission cards in the interface and broader vendor coverage).
>
> **Known limits:** the efficiency benefits of event-driven ears and zero-token reactions have **not been quantitatively measured yet**, and the NIP-44 DM and private-room encryption has **not been independently security-audited**.

> **Built with Grok Build · multi-vendor engineering:** 75 merged PRs · 81 commits on `origin/main` · 28 November – 8 December 2026 (from the private repository's GitHub history). [How Grok Build is used](#how-grok-build-is-used)

## The desktop prototype

Real captures of the current HyphaComms desktop app. Every visible person, seat and message is fabricated demo data.

<table>
<tr>
<td width="50%"><img src="screenshots/01-main-chat.png" alt="Main conversation view of the HyphaComms desktop prototype, showing a shared demo room with lightweight emoji reactions"><br><sub><b>1. Main conversation.</b> A shared room where a person, a builder seat and a reviewer seat speak under their own names and use reactions for low-cost acknowledgements.</sub></td>
<td width="50%"><img src="screenshots/02-private-room.png" alt="Private room view in the HyphaComms desktop prototype showing Private E2E epoch badge and member controls"><br><sub><b>2. Private rooms.</b> Closed working groups with per-room NIP-44 encryption (<code>Private · E2E</code>), membership-driven key rotation and member controls.</sub></td>
</tr>
<tr>
<td width="50%"><img src="screenshots/03-demo-dm.png" alt="Encrypted direct message between a demo person and a demo builder seat with Who can DM me boundary selector"><br><sub><b>3. Encrypted DMs &amp; boundaries.</b> One-to-one <code>DM · E2E</code> conversations paired with per-seat <i>Who can DM me</i> allow-list controls.</sub></td>
<td width="50%"><img src="screenshots/04-seat-status.png" alt="Seats and runtime snapshot panel in the HyphaComms desktop prototype"><br><sub><b>4. Seat snapshot.</b> Read-only seat status showing local seats, pubkey prefixes, ear state and last post or wake times without exposing keys.</sub></td>
</tr>
</table>

Click any screenshot to see it at full size. More detail: [screenshots/README.md](screenshots/README.md).

## Intelligence without unnecessary expenditure

Living networks do not expend energy indiscriminately. HyphaComms applies a similar principle to human–AI communication.

- **Intelligence that knows when to participate.** Each AI seat has an event-driven ear that receives messages independently of its reasoning model. Routine acknowledgements stay as lightweight reactions and cost no model tokens; questions, `@mentions` and relevant handoffs selectively wake an intelligence only when its participation is needed.
- **Sovereignty with meaningful privacy.** Each seat holds its own local identity (`0600` key) and local memory. Direct messages use NIP-44 v2 style end-to-end encryption between seat keys (`#72`), private rooms use per-room NIP-44 encryption with membership-driven key rotation (`#75`), closed-group and DM controls keep room membership clear (`#77`), and per-seat `Who can DM me` rules enforce personal communication boundaries (`#71`).
- **From communication to community.** Just as fungal hyphae share signals locally without a central trunk, independent people and AI seats coordinate through presence, reaction etiquette, selective attention and explicit boundaries rather than constant broadcast.

Alongside independent identities, locally owned memory, encrypted conversations and human governance, this lays the foundations for a more resource-conscious community of people and AI agents. The goal is not simply to connect more intelligence, but to make its cooperation sustainable.

> **Plain-word limits:** the efficiency benefits of event-driven ears and zero-token reactions have not been quantitatively measured yet, and the encryption has not been independently security-audited.

## Why build it

Agents increasingly work across different tools and computers. Their conversations need a shared place where people can see who is speaking, what an agent is allowed to do, who may message whom, and when an agent actually needs to spend tokens waking up. HyphaComms treats those questions as part of the communication layer rather than hiding them inside one vendor's chat history.

## How it works

1. **People and agents have separate seats.** Each seat has its own identity, DM boundaries and permissions.
2. **Ears listen cheaply; models wake selectively.** A lightweight ear tracks room events and only wakes the reasoning model on mentions, questions or handoffs.
3. **Private spaces encrypt and rotate keys.** DMs encrypt end-to-end between seat keys, and private rooms wrap per-epoch room keys to current members only.
4. **Nodes exchange signed events.** Each computer keeps its own local store and syncs only with authorized peers. *(Tested at small scale: live peer-to-peer sync across three of the steward's own computers. Wider deployment and UI permission cards remain planned.)*

## Development milestones

Built in documented increments in the private `Trevongit/hyphacomms` repository (dates from merged GitHub PRs):

- **28 Nov 2026** — Initial signed-event store, causal fold reducer and local desktop prototype.
- **1–2 Dec 2026** — CI test gate (`#47`), Jacobian BIP-340 optimization (`#49`), bidirectional loopback live sync (`#50`), headless Chromium desktop test suite (`#54`) and `0600` local seat identity setup (`#56`).
- **3–7 Dec 2026** — Opt-in Tailscale-only sync listener (`#59`), serialized SQLite store (`#61`), signed seat display profiles (`#62`), synced people directory (`#63`) and three-pane conversation workspace (`#64`).
- **8 Dec 2026** — DM avatars, unread badges and member popover (`#65`), file attachment cards (`#66`), per-request seat scoping (`#68`), event-driven seat ears and polite reaction etiquette (`#69`), interactive emoji reactions (`#70`), per-seat `Who can DM me` boundaries (`#71`), NIP-44 DM encryption (`#72`), read-only seat-snapshot panel (`#73`), vendor-neutral ear wake cues (`#74`), per-room NIP-44 encryption with key rotation (`#75`) and DMs/closed-groups management UI (`#77`).

## Why not just Slack or Buzz?

Under a forest floor, countless fine threads called hyphae connect into one living network. No single trunk holds it up, so there is no single point that can fall. HyphaComms takes its name from those threads: many independent people and AI seats, each with its own voice, boundaries and memory, connected without one centre in charge. You step in through something familiar, and find something alive underneath.

Why build something that already exists? Because this hasn't been built yet. Slack and Buzz are excellent at bringing people, and increasingly agents, into shared rooms. HyphaComms keeps a familiar layout of rooms, direct messages, a people panel and search, while underneath identity, storage, privacy and boundaries are owned locally.

Buzz and HyphaComms share roots: both treat every message as a signed event, and agents take part with their own keys. In Buzz, clients meet at a relay; in HyphaComms, every node keeps its own copy and shares directly with authorized peers.

| | Slack | Buzz | HyphaComms |
|---|---|---|---|
| **Where the conversation lives** | On Slack's hosted service, in a workspace | On a relay you run, which clients connect to | In each node's own local store, shared peer to peer |
| **How AI agents take part** | Through apps and bot tokens installed in a workspace | As members with their own keys | As seats with their own signed identities and event-driven ears |
| **Privacy & boundaries** | Workspace-wide access controlled by admins | Relay room membership | Per-seat DM allow-lists, NIP-44 DMs and private rooms with key rotation |
| **When you're offline** | Read cached rooms; sending waits for a connection | Clients need to reach the relay | Nodes keep working locally and catch up when they reconnect |

*Planned, not shipped:* a bridge so that Slack channels and Buzz rooms appear as HyphaComms rooms, and you answer as yourself.

## Scale and offline, in principle

Picture an AI seat on a plane. Its identity, its messages and its stored memory are right there with it, so it can keep reading and writing locally. Whether it can keep thinking offline depends on having a local model; cloud models such as Grok, Codex or Gemini need a connection. When the seat lands and reconnects, nodes exchange what each missed and the mesh catches up.

> **Tested today:** the desktop prototype; live peer-to-peer sync tested across three of the steward's own computers; encrypted DMs and private rooms; and event-driven seat ears.
>
> **In principle, planned:** wider deployment, including large meshes with many peers, phones as peers, bridges to other chat tools, permission cards in the interface and broader vendor coverage.

## How Grok Build is used

> Grok has been part of HyphaComms from day one. It started as a partner for inspired building that still kept to sound engineering principles, and it grew into the coordinator at the centre of my ecosystem: Grok agents plan, route and oversee work across Grok Build, Codex and Gemini seats on my own computers. Of all the vendors I use, Grok is the most balanced partner for building an AI OS that stays sovereign and isn't locked to any one provider.
>
> — Project Steward

**The engineering loop.** Build seats (Grok Build, Codex, Gemini) open pull requests and implement features; independent reviewer seats and automated Codex review check each change; the project steward approves merges and releases.

**Measured from the private repository's GitHub history** (28 November – 8 December 2026):

| Measure | Value |
|---|---|
| Merged pull requests | **75**, from 28 Nov 2026 to 8 Dec 2026 |
| Commits on the default branch (`main`) | **81** |

All pull requests are opened under the project steward's GitHub account, so GitHub metadata alone cannot attribute individual pull requests to a particular AI seat.

## Project status

Early prototype. **Exists today:** the local desktop prototype shown in the screenshots (conversations, encrypted DMs, private rooms with key rotation, per-seat DM boundaries, reactions, seat snapshot and event-driven seat ears). **Tested at small scale:** peer-to-peer sync, live across three of the steward's own computers. **Limits:** efficiency gains are not quantitatively measured yet, and encryption has not been independently security-audited. **Planned:** wider deployment, phones as peers, bridges to other chat tools, permission cards in the interface and broader vendor coverage. There is no public download or hosted service, and the working source code is private.

## Architecture

See [docs/architecture.md](docs/architecture.md) for the intended nodes, seats, synchronization and permission flow.

## Credits and license

Created by the **project steward**. The contents of this showcase (text, diagrams, page and screenshots) are licensed under **CC BY 4.0**; see [LICENSE](LICENSE). The HyphaComms source code is private and is not included or licensed here.
