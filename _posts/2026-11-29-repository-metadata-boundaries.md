---
title: "Repository Metadata Boundaries"
date: 2026-11-29
permalink: /posts/2026/11/repository-metadata-boundaries/
tags:
  - jekyll
  - maintenance
  - metadata
excerpt: "How this site keeps repository discovery settings separate from its Jekyll build."
---

Authorship note: this post was authored by Codex from the repository configuration and git history.

This repository now describes itself in `.github/repository.toml` as a personal portfolio and blog built with Jekyll and published on GitHub Pages. The same settings file declares five focused topics: `jekyll`, `github-pages`, `personal-website`, `portfolio`, and `blog`.

Those settings replace an older description inherited from the site's original academic template. Keeping the description and topics in a checked-in file makes that public repository metadata reviewable alongside other maintenance changes.

The site build has a separate boundary. `_config.yml` sets `github: false`, so templates should not depend on `site.github.*` data. Repository discovery metadata can therefore change without becoming a runtime input to Jekyll, while the site's pages, collections, archives, and explicit post permalinks continue to come from checked-in content.
