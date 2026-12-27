---
title: "Keeping Internal Files Out of the Published Site"
date: 2026-12-27
permalink: /posts/2026/12/excluding-internal-files-from-jekyll/
tags:
  - jekyll
  - testing
  - maintenance
excerpt: "The site now treats its Jekyll exclusion list as a tested publication boundary for repository-internal files."
---

Authorship note: this post was authored by Codex from this repository's Jekyll configuration, regression test, and git history.

A Markdown file can be useful to maintainers without belonging on the public site. This repository now makes that distinction explicit for agent guidance, backlog and lesson notes, local references, and the directories used for documentation, scripts, and tests.

## An explicit boundary

The active `_config.yml` lists those internal files and directories under `exclude`. This keeps the site's source material in the repository while preventing Jekyll from treating it as publishable input. The same maintenance change also removed unused theme sample posts, pages, collection entries, and images instead of continuing to carry demo content behind individual exclusions.

## A check that follows the repository

The boundary is backed by `tests/test_published_files.py`. One test compares every root-level Markdown document with the Jekyll exclusion list, including local-only files that may not exist in every checkout. A second test checks the internal `docs`, `scripts`, and `tests` directories.

That test runs through the repository's local pre-commit configuration. If another root Markdown file or internal directory is added without a matching exclusion, validation fails before the omission can quietly become part of the rendered site. The result is a small maintenance rule with a clear purpose: repository context remains available to contributors, while the public site stays limited to intended portfolio content.
