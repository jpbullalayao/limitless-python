---
name: upgrade-package
description: >-
  Prepare and submit a limitless-python package upgrade: choose the semver bump,
  update pyproject.toml and CHANGELOG.md, then open a release PR or commit the
  bump onto an existing upgrade PR. Use when the user asks to bump the version,
  release, publish, submit an upgrade, ship the next limitless-python version,
  or runs /upgrade-package.
---

# Upgrade package

Submit the next `limitless-python` version.

## Workflow

### 1. Inspect release state

From the repo root, fetch and read:

```bash
git fetch origin main --tags
git show origin/main:pyproject.toml
git show origin/main:CHANGELOG.md
git tag -l 'v*' --sort=-v:refname
gh pr list --state open --json number,title,headRefName,url,baseRefName
```

Record:

- `CURRENT_VERSION` from `origin/main` `pyproject.toml`
- `LAST_TAG` = `v{CURRENT_VERSION}` when that tag exists
- Unreleased notes under `CHANGELOG.md` `## [Unreleased]`
- Any open upgrade PR: title or branch like `chore: release …` / `chore/release-…`, or a PR whose diff is mainly `pyproject.toml` + `CHANGELOG.md`

If `LAST_TAG` is missing, warn that tags and `pyproject.toml` are out of sync and use the latest `v*` tag as the diff baseline.

### 2. Choose the target version

If the user gave an explicit version (`2.1.0`, `v2.1.0`, "bump to 2.1.0"), use that after stripping a leading `v`. Reject invalid semver.

Otherwise analyze `LAST_TAG..origin/main` (commits + diff) and pick the highest applicable bump:

| Bump | Use when |
|------|----------|
| **major** | Breaking public API: removed/renamed exports, incompatible call or return-shape changes |
| **minor** | New backward-compatible features or public API (`feat:`, new client/config/resource) |
| **patch** | Fixes, docs, chores, internal refactors with no new public API |

Default to **patch** only when nothing user-facing was added. Compute `NEXT_VERSION` (`2.0.0` + minor → `2.1.0`).

If `LAST_TAG..origin/main` is empty and `CURRENT_VERSION` is already tagged, stop: nothing to release.

If `origin/main` already has `NEXT_VERSION` in `pyproject.toml` and that version is untagged, the bump is already on `main`; do not open another upgrade PR.

State the recommendation in 1–3 sentences before editing. If the user asked to submit/release/upgrade, proceed with the recommendation unless they named a different version. If they only asked what bump to use, stop after the recommendation.

### 3. Choose the destination

**Existing upgrade PR** — check it out and commit there. Do not open a second upgrade PR.

**Current branch already has an open PR and the user asked to include the upgrade on that PR** — commit the bump onto that branch.

**Otherwise** — start from latest `origin/main` on a new branch `chore/release-<NEXT_VERSION>`.

If the current checkout is dirty or is on unrelated work, do not switch it. Create a separate worktree:

```bash
git worktree add -b chore/release-<NEXT_VERSION> <worktree-path> origin/main
```

Use an existing worktree for the upgrade branch when one is already present. Keep the upgrade diff limited to `pyproject.toml` and `CHANGELOG.md` unless the user asked to include other files.

### 4. Apply the bump

1. Set `[project] version` in `pyproject.toml` to `NEXT_VERSION`.
2. Update `CHANGELOG.md`:
   - Keep `## [Unreleased]` at the top, with no leftover notes for this release.
   - Add `## [<NEXT_VERSION>] - <YYYY-MM-DD>` using today's date.
   - Move or rewrite the Unreleased notes under that heading. Use `### Added` / `### Changed` / `### Fixed` as needed. Notes must match the user-facing diff since `LAST_TAG`, not internal commit titles.
   - Add a compare link:
     `[<NEXT_VERSION>]: https://github.com/jpbullalayao/limitless-python/compare/v<CURRENT_VERSION>...v<NEXT_VERSION>`
3. Confirm `v<NEXT_VERSION>` does not already exist on the remote.

If an existing upgrade PR already has the correct version, changelog, and base, do not create an empty commit. Return that PR URL.

### 5. Commit, push, and submit

Commit only the upgrade files. Message style: `chore: release <NEXT_VERSION>`.

If no PR exists for the branch, create one.

If a PR already exists, push the new commit and return the existing URL. Update the PR title/body if the version changed.

Return the PR URL, the version bump, and that publish happens only after merge to `main`.

## Edge cases

| Scenario | Behavior |
|----------|----------|
| Feature PR merged, version unchanged | Open or update the upgrade PR; do not assume publish already ran |
| Open `chore/release-*` PR | Commit to that PR |
| Target tag already exists | Stop and report the conflict |
| Dirty or unrelated current branch | Use a separate worktree from `origin/main` |
| User names a version | Use it; still update changelog and PR |
| `gh` auth failure | Stop, show the error, ask the user to run `gh auth login` |
| Nothing unreleased since `LAST_TAG` | Stop; do not bump |
