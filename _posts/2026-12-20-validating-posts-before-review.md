---
title: "Validating a Post Before Review"
date: 2026-12-20
permalink: /posts/2026/12/validating-posts-before-review/
tags:
  - automation
  - jekyll
  - testing
excerpt: "The weekly authoring path checks repository hygiene and the rendered Jekyll site before preparing a review branch."
---

Authorship note: this post was authored by Codex from this repository's authoring script, validation configuration, and git history.

This site's automated authoring path does not treat a finished Markdown draft as a finished run. Before it prepares a branch for review, the local script verifies that a post dated for the current day exists and then passes the checkout through the repository's normal validation tools.

## Check the repository first

The first gate is `pre-commit run --all-files`. Its configured hooks check whitespace, end-of-file markers, YAML, large added files, merge markers, private keys, and secrets. Because some hooks can rewrite files, the authoring script allows a second pass; a run that still fails stops before a commit is created.

## Check the site as a site

Text-level checks cannot show whether Jekyll accepts the result. The script therefore runs `bundle exec jekyll doctor`, followed by a full build using `_config.yml` and the local `_config.dev.yml` override. A failed health check or build also stops the run and preserves the temporary worktree for inspection.

This is a narrow boundary, not an editorial verdict. It establishes that the proposed change satisfies the repository checks and can render with the site's documented local configuration. Review and publication remain later steps, so build correctness does not become a substitute for reading the post.
