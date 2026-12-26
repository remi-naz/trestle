# Releasing Trestle

A release is one click: **Actions → Release → Run workflow** (on `main`), then pick the bump (`minor` for new features, `patch` for fixes, `major` for breaking changes).

It then:

1. Moves `[Unreleased]` in `CHANGELOG.md` to the new version with today's date, and bumps the version in `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `gemini-extension.json` and the README status line. It stops if `[Unreleased]` is empty or the three manifests disagree.
2. Opens a "Release X.Y.Z" pull request, waits for the `validate` check, and squash-merges it (GitHub signs that commit).
3. Tags the merged commit `vX.Y.Z` and creates the GitHub release with the changelog entries as notes.
4. Unless you untick the box, opens and merges a pull request in `plugin-basket` that moves Trestle's `ref` to the new tag. Until that merges, installs keep getting the old version.

So the changelog is the one thing to prepare: every pull request adds its line under `[Unreleased]`.

Tags made this way are annotated but not signed (earlier tags were signed by hand). Rulesets only require signed commits, and GitHub signs the release commit.

## One-time setup

The workflow needs a GitHub App, because pull requests and releases made with the default token don't start other workflows, and `main` only lets approved actors merge.

1. Create a GitHub App (Settings → Developer settings → GitHub Apps) with repository permissions **Contents: read and write**, **Pull requests: read and write**, **Metadata: read**. No webhook. Install it on `trestle` and `plugin-basket`.
2. In the app's settings, generate a private key.
3. In `trestle` → Settings → Secrets and variables → Actions, add `PR_COMBI_BOT_CLIENT_ID` (the app's client ID) and `PR_COMBI_BOT_PRIVATE_KEY` (the whole `.pem` file).
4. In `trestle` → Settings → Rules → Main Protection, add the app under **Bypass list**, with the mode "For pull requests only". The ruleset asks for two approving reviews, which the release pull request can't get otherwise.

The workflow uses the same App and secret names as the author's other projects (PR combi bot), so if that App is already installed on these two repositories and on the ruleset's bypass list, only the two secrets are left to add.

To check the script without releasing, run `python3 .github/scripts/release.py minor --notes-file /tmp/notes.md` in a throwaway clone and read the diff.
