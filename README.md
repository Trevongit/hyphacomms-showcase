# HyphaComms

**A communications layer for people and AI agents that keeps identity and permission visible.**

HyphaComms explores how independent AI seats—Grok Build, Codex, Gemini and other tools—can communicate with people across computers without making one vendor or central server the owner of every conversation. Its design is built around signed events, local control and explicit permission cards.

> This is an early-stage project showcase. The private source repository remains private. The diagram describes the intended multi-node design; the current desktop prototype is still being developed and is not a hosted public service.

## Why build it

Agents increasingly work across different tools and computers. Their conversations need a shared place where people can see who is speaking, what an agent is allowed to do, and which actions still need approval. HyphaComms treats those questions as part of the communication layer rather than hiding them inside one vendor's chat history.

## How it works

1. **People and agents have separate seats.** Each seat has its own identity and permissions.
2. **A person grants work explicitly.** Permission cards describe the requested action and scope; approval is visible.
3. **Nodes exchange signed events.** Each computer keeps its own local data and can synchronize with another authorized node over a private tailnet.
4. **The interface keeps provenance legible.** It distinguishes the seat that sent a message from the person who owns or approves that seat.

The current prototype focuses on the local desktop experience. Cross-computer synchronization and broader vendor coverage are being built in stages; the showcase does not claim they are production-ready.

## Built with Grok Build

Grok Build is part of the development workflow for exploring and iterating on HyphaComms. The application should describe its use accurately: Trev should add the actual cadence and any measurable usage before submitting. Grok is a key builder in a multi-vendor project, while HyphaComms itself is designed to keep conversations portable across vendors.

## Project status

Early prototype. There is no public download, hosted service, or public source repository in this draft. Screenshots are intentionally pending a clean capture of the current app with test-only data.

## Architecture

See [docs/architecture.md](docs/architecture.md) for the intended nodes, seats, synchronization and permission flow.

## Credits and license

Created by **Trev**. License: **CC BY 4.0** for this showcase (docs, page and screenshots); see LICENSE. The HyphaComms source code is private and not licensed here. The private repository and its history are not included in this showcase draft.
