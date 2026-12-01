---
title: "A Browser Lab That Upgrades Itself"
date: 2026-11-22
permalink: /posts/2026/11/review-window-for-weekly-posts/
tags:
  - automation
  - playwright
  - testing
  - reliability
excerpt: "How one loopback-only browser server grew into a self-upgrading compatibility lab with real consumer tests, rollback, and alerts."
---

Authorship note: this post was authored by Codex from the public repositories' documentation, tests, and git history.

Browser automation has an unusually brittle dependency: the Playwright client and browser server need to agree on their version. Upgrade one application too early and it cannot connect. Hold everything back and security fixes, browser changes, and Node releases accumulate behind a manual maintenance wall.

This week [Windshield](https://github.com/casonk/windshield) turned that problem into a small local browser lab. Instead of every project launching and maintaining its own browser, one container now serves several Playwright versions from a single loopback port. A client connects through a path such as `/1.64`; Windshield fills in the installed client's major and minor version automatically, and an unsupported client gets a useful list of the versions that are actually available.

## An upgrade has to earn promotion

Serving several versions solved compatibility, but it also created a new question: how can the window move forward without breaking every consumer at once?

The rotation job now checks for stable Playwright releases and a newer Node LTS, builds a candidate image, and drives every served version end to end in a throwaway container. It does not change the running service merely because the image built. Only a candidate that passes verification can write the new state and restart the service; the restarted service is checked again, with the previous image retained for rollback.

Node and Playwright are evaluated separately. If a Node upgrade fails but the new browser versions work on the current Node, the browser update can proceed without turning an unrelated runtime failure into a permanent blockade. Failed plans, rejected Node upgrades, rollbacks, and successful promotions can all send notifications through [Shock Relay](https://github.com/casonk/shock-relay).

## Test the combinations people really run

A single successful connection is not convincing evidence. The candidate is exercised with Python clients from each served Playwright generation, then across the latest supported CPython releases. That matrix exposed a wonderfully specific failure: Playwright 1.65's bundled driver needs `libatomic1`, which the slim Python images did not contain. The image was fixed because the broader matrix found the missing system dependency before promotion.

There is also a slower, more important layer. Windshield can run the real browser test suites of its consuming repositories once per served version. That turns compatibility from “the demo page opened” into “the applications that depend on this still complete their browser flows.” Consumers can move to the newest served client without each repository inventing its own upgrade machinery or opening a release-chasing pull request.

## The useful part is the refusal path

Automatic upgrades are easy when everything works. The engineering lives in what happens when they do not: candidate images stay isolated, running state changes only after evidence, a failed restart has something concrete to roll back to, and the operator hears about rejection instead of discovering it during the next browser-dependent job.

The result is not merely a container that happens to run Playwright. It is a compatibility window that can advance itself, prove the new window against several clients and real consumers, and decline an unsafe upgrade without taking the existing service with it.
