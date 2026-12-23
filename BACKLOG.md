# BACKLOG.md

Portfolio backlog for this repository. Pending items are candidates for execution —
manually or via crew-chief. Entries sourced from archility audit are tagged
`[archility:YYYY-MM-DD]`; manual entries use `[manual:YYYY-MM-DD]`.

The archility twice-weekly job populates this file automatically via `archility audit --write-backlog`.
To execute a backlog item with crew-chief: `crew-chief agent "Work on item: <item text>"`.
Mark items `[x]` when complete and move them to Done.

## Pending

- [ ] [manual:2026-10-16] **Refresh the site so it is professional and current** —
  the site is out of date, so the CV and resume header no longer link to it
  (the link is hidden locally until this is done). Bring the about page, CV
  page (`_pages/cv.md`), and talks, publications, and portfolio entries up to
  date with the current CV: recent roles, current skills, and the EcoCAR
  talk date (the CV says Winter 2023, the site says April 2024). Clear out
  leftover theme sample pages and posts, then review the layout and styling.
  When done, restore the website link in the CV header.
  Done 2026-12-23: theme sample pages, posts, collections and images removed;
  internal files (agent guides, backlog, `docs/`, `scripts/`) no longer
  published; home, CV, projects and talks pages checked at desktop and phone
  widths with no overflow or broken images. **Requires human:** supply or approve
  the current CV facts to publish (roles, skills, talks, publications, portfolio),
  confirm the EcoCAR talk date, then restore the CV header link after the site is live.

- [ ] [manual:2026-10-15] **Ask GitHub Support to purge pre-rewrite commits** — this
  repository's published history was rewritten (most recently on 2026-10-15,
  to remove per-commit AI attribution trailers). GitHub keeps serving the old
  commits to anyone with a hash, and through the read-only `refs/pull/*` refs
  of earlier pull requests, until Support garbage-collects them. The request
  is filed once for the whole portfolio from traction-control's backlog; mark
  this done when an old hash returns 404 here. Never push an old clone's
  history back. Old commits still reachable through `refs/pull/*` on 2026-12-23.
  **Requires human:** file the portfolio-wide GitHub Support purge request and confirm old commits return 404.

## In Progress

## Done

- [x] [manual:2026-12-23] **Run CI jobs only when relevant files change.** No change needed: CI here is short lint or validation, so a detection job would cost as much as it skips.
