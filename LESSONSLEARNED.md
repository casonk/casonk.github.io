# LESSONSLEARNED.md

Tracked durable lessons for `casonk.github.io`.
Unlike `CHATHISTORY.md`, this file should keep only reusable lessons that should change how future sessions work in this repo.

## How To Use

- Read this file after `AGENTS.md` and before `CHATHISTORY.md` when resuming work.
- Add lessons that generalize beyond a single session.
- Keep entries concise and action-oriented.
- Do not use this file for transient status updates or full session logs.

## Lessons

- Document the repository around its real execution, curation, or integration flow instead of only the top-level folder list.
- Keep local-only, private, reference-only, or generated boundaries explicit so published or runtime behavior is not confused with offline material or non-committable inputs.
- Re-run repo-appropriate validation after changing generated artifacts, diagrams, workflows, or other CI-facing files so formatting and compatibility issues are caught before push.

- Jekyll portfolio sites should be diagrammed around the content collections, config/data overlays, theme/layout rendering, optional offline generators, and the rendered `_site/` output rather than around whichever helper folder happened to be detected first.
- Keep local-only source boundaries such as `private_data/`, reference configs, and optional generators like `talkmap.py` explicit in the architecture so the published site flow is not confused with offline authoring helpers.
- In this repo, `pre-commit run --all-files` currently normalizes whitespace and EOF markers across many untouched legacy scaffold files; use file-scoped hooks for targeted site edits during iteration, but expect a broader formatting sweep before any push that relies on all-files validation.
- Scheduled repo-writing agents should run from temporary clean git worktrees rather than the maintainer's live checkout, so unattended publishing does not depend on whether the day-to-day workspace is dirty.
- The systemd service PATH must include `%h/bin` (i.e., `~/bin`) for `bundle exec jekyll` to resolve. Jekyll is installed as a user gem at `~/bin/jekyll`; without `~/bin` in PATH the service exits 127 even though `bundle exec -- which jekyll` resolves correctly in an interactive shell.

### 2026-11-15 — Writing a post that summarises other repositories

- When asked to add to "the latest post", check what it is. The newest post was an unrelated automation note, so a
  topical piece was published as a new post instead of bolted onto it.
- Public posts name public repositories only, and carry no hostnames, addresses, tokens or personal details; grep the
  draft for them before the pull request.
- Check every claim against the repositories' own history before publishing, and soften anything subjective.

### 2026-11-30 — Portfolio posts need a story, not a quota

- Do not publish a post merely to satisfy a weekly cadence. If there is no meaningful, source-backed story, skip the week.
- Inspect the relevant public project repositories rather than limiting evidence to this site's maintenance history.
- Build posts around the problem, stakes, surprises, decisions, and demonstrated result; factual writing can still convey why the work mattered.
- Avoid posts about blog machinery, metadata, or repository boundaries unless the work produced a genuinely useful lesson beyond this site's own upkeep.

### 2026-12-23 — GitHub Pages renders Markdown without front matter

- The hosted build publishes every root and subdirectory Markdown file unless `_config.yml` excludes it, so
  agent guides, the backlog and `docs/` were live pages. Exclude each new internal file or directory;
  `tests/test_published_files.py` checks root Markdown and the internal directories.
