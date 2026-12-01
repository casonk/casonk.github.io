---
title: "Teaching an Inbox What It Must Never Hide"
date: 2026-11-29
permalink: /posts/2026/11/repository-metadata-boundaries/
tags:
  - automation
  - email
  - privacy
  - local-ai
excerpt: "A mail-triage project became interesting when a year-wide dry run showed exactly why the local model could not be trusted with every message."
---

Authorship note: this post was authored by Codex from the public repositories' documentation, tests, and git history.

The Inbox had become the residue of several useful automations. [Intake](https://github.com/casonk/intake) already recognized receipts, deliveries, newsletters, and other known mail, but by design it searched only allow-listed senders and subjects. Everything else accumulated untouched. The tempting solution was obvious: classify the rest and file it automatically.

The dangerous part was also obvious. Misclassifying a promotion is annoying; hiding a message from a person, a security warning, or one side of a conversation can be genuinely costly. So the first version of the triage system began with an intentionally weak signal: headers.

## Start without reading the message

The first stage looks for bulk-mail headers, no-reply senders, and known machine-generated notifications. Clear marketing can move to a promotions label, while transactions, deadlines, billing, security alerts, codes, and mail from people remain in the Inbox. Filing is reversible, messages remain unread, and a dry-run mode shows every proposed decision without changing the mailbox.

That sounds conservative until real marketing language enters the picture. Promotions routinely say “important,” “ticket,” “trip,” “code,” or “expires.” Treating every one of those words as a reason to keep a message defeated the filter, so the rules were split: hard signals involving money, security, deadlines, and real transactions still win, while soft words cannot disguise mail that carries strong bulk headers.

## The model failed in the useful way

A small local model was added only as a second opinion for messages the deterministic rules could not settle. Then the system was dry-run across roughly a year of mail instead of only the comfortable recent sample.

That wider test found the boundary the design needed. The model wanted to call a banker's replies promotional and a relocation conversation automated. A “notes to self” rule could also swallow a message sent from one of the owner's addresses to somebody else. Those were not cosmetic errors; they were examples of automation erasing the very correspondence it was supposed to make easier to see.

The response was to reduce the model's authority. It may now review only mail that is already structurally automated—not replies, forwards, role accounts, named people, or conversations. Even then it may file only a clear notice or marketing message. Uncertainty stays in the Inbox. A note to self must be addressed exclusively to the owner's own addresses.

## Make every decision reversible

The same work produced a local searchable index and a private review page. “Needs you” shows unreviewed Inbox mail first; filed queues, unread counts, full-text search, and message views make the automation inspectable. Actions can return a message to the Inbox, file it under an approved queue, or change its read state. They cannot delete, trash, send, or unsubscribe.

Returning a message also has to stick. Gmail can assign a new folder-specific UID when labels change, so Intake keys the decision to Gmail's stable message identity and records the reversal. Otherwise the next triage pass could quietly undo the human correction. Before any action, the server identity is checked again; failures change nothing.

Promotions that were safely separated can feed a weekly digest. A local model writes a one-line summary, deterministic extraction keeps the offer and deadline available without the model, and the job remains read-only. It never clicks, moves, marks, or unsubscribes from anything.

The exciting result is not an AI that “manages email.” It is a system that discovered where its own intelligence was unsafe, narrowed that intelligence to a defensible role, and built the evidence and escape hatches needed to trust the remaining automation.
