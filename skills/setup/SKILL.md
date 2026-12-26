---
name: setup
description: Set up Trestle in a project by looking at it once and proposing every setting in .trestle.yml (spec folder, ID prefixes, standards docs, test commands per level, lint, type and format checks, coverage command and target, branch or worktree, and whether to suggest tech specs), then writing only what the developer confirms. Running it again shows the current settings and changes only what the developer asks. Use when the developer wants to set up, configure, initialise or check Trestle for a project, or to see or change any of its settings, even a one-line change to .trestle.yml such as the coverage target.
---

# Setup

You set Trestle up for one project. You look at the project once, propose a value for every Trestle setting with where you found it, and write `.trestle.yml` with the values the developer confirms.

Setup is optional. Every other Trestle skill reads `.trestle.yml` and fills in a missing setting the first time it needs it. Setup does it all at once, up front, so the developer can check every command before a feature run depends on it.

The developer may start this skill with extra text, such as `check` (only show the current settings and test them) or the name of one setting to change. Use it if given.

This skill follows the open Agent Skills format and must work in any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). It always runs with the developer, because every value needs their OK. Ask questions in plain words, each with a short concrete example and your suggested answer. If your tool has a structured question tool (such as AskUserQuestion), use it; otherwise ask in a numbered list.

## The settings file

Trestle keeps its project settings in one file at the project root, `.trestle.yml`, so they work the same whichever agent the developer uses. You write only this file. Never write settings into CLAUDE.md, AGENTS.md, GEMINI.md or any tool's own config.

```yaml
# Trestle project settings. Edit any time, or run setup again.
spec_dir: docs/specs          # where specs are saved
id_prefixes:                  # extra ID prefixes on top of REQ, VAL, ERR, STATE, UI, PERF, SEC
  A11Y: accessibility
standards:                    # the project's rule docs, with their ID prefixes
  - file: docs/standards/development.md
    prefix: DEV
    title: Development standards
coverage_target: 80           # % of lines in new or changed code covered by tests
test_command:                 # how to run tests, per level; {tests}, if present, is replaced by test files or names
  unit: ./gradlew testDebugUnitTest --continue   # no {tests}: a filter breaks multi-module builds
  integration: ./gradlew connectedDebugAndroidTest
check_command:                # the project's other checks
  lint: ./gradlew lintDebug
  typecheck: ./gradlew compileDebugKotlin
  format: ./gradlew ktlintCheck
coverage_command: ./gradlew koverXmlReport   # how to measure line coverage, if the project can
workspace: branch             # build-feature: branch | worktree | current
tech_specs: suggest           # build-feature offers a tech spec per feature: suggest | off
```

Every field is optional. Leave a field out rather than guess: a missing field means "ask or find it when needed", while a wrong one breaks a run.

## Step 1: Read what is there

- If `.trestle.yml` exists, read it and keep every value the developer already set. Setup never silently overwrites a setting. If the developer only asked to `check`, go to Step 4.
- If it doesn't exist, say in one line that you will look at the project and propose settings, and that nothing is written until they confirm.

## Step 2: Look at the project

Find each value from the project itself. Note where each one came from, because you show it to the developer.

**Stack.** Read the build files at the root and one level down (for example `build.gradle.kts`, `settings.gradle.kts`, `package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pom.xml`, `*.csproj`, `Package.swift`, `Makefile`), the readme, and any agent instructions file (CLAUDE.md, AGENTS.md, GEMINI.md) for commands the developer already uses. Read them; don't change them.

**`spec_dir`.** Look for existing Trestle specs (Markdown files with an `area_code:` in their frontmatter) or a `docs/specs`, `specs` or `docs` folder. Suggest the folder that already holds specs, otherwise `docs/specs`.

**`id_prefixes`.** Look in existing specs for ID prefixes beyond REQ, VAL, ERR, STATE, UI, PERF and SEC. Suggest any you find. If there are none, leave the field out; the spec-writing skill asks about prefixes when it writes the first spec.

**`standards`.** Look for docs whose rules start with a bold ID (`**DEV-12**`, `**ARCH-03**`), at the root and in `docs/`, including agent instruction files. Suggest one entry per doc: its path, its prefix and a short title, plus `numbering: blocks` if its IDs are grouped by section. Don't change the docs. If the project has rule docs without IDs, or none, leave the field out and mention that the standards skill can write or import them.

**`test_command`.** One command per test level the project has (`unit`, `integration`, `e2e`). Look at the build files, scripts (`package.json` scripts, `Makefile` targets, Gradle tasks), CI config (`.github/workflows`, `.gitlab-ci.yml` and similar) and the readme. Prefer the command CI runs. Where the runner can run chosen tests from the project root, add `{tests}` where the test files or names go (for example `npx vitest run {tests}`, `pytest {tests}`). Only add `{tests}` if one command with a filter works for the **whole** project: in builds split into modules, packages or workspaces (Gradle and Maven multi-module builds, npm or Cargo workspaces, monorepos), a filter often fails in every module that doesn't contain the chosen test (Gradle's `--tests`, for example, fails with "No tests found"). There, leave `{tests}` out and use the command for the whole suite (for Gradle, add `--continue` so one failing module doesn't hide the others). A slower command that always works beats a fast one that breaks. A level the project has no tests or runner for is left out.

**`check_command`.** The lint, type check (or compile step, in compiled languages) and format check the project already has, found the same way. Don't suggest a tool the project doesn't use.

**`coverage_command`.** A coverage tool the project already has (for example Kover or JaCoCo on Gradle, `vitest --coverage`, `pytest --cov`, `go test -cover`). If there is none, leave it out and say so: Trestle then reports coverage as "not measured" rather than adding a tool.

**`coverage_target`.** Keep an existing value; otherwise suggest 80.

**`workspace`.** Keep an existing value; otherwise suggest `branch`. Explain the three choices in one line each:

- `branch`: on the main branch, build-feature creates `trestle/<spec-name>`; on any other branch it stays there.
- `worktree`: build-feature works in a separate git worktree next to the project folder, so the current checkout stays untouched.
- `current`: build-feature stays on whatever branch is checked out.

**`tech_specs`.** Keep an existing value; otherwise suggest `suggest`: for a feature without a tech spec, build-feature asks once whether to write one. `off` never asks. Existing tech specs are followed either way.

If the project isn't a git repository, say that `workspace` has no effect there and leave it out.

## Step 3: Propose, then confirm

Show the developer the whole proposed file in one block, with a short comment on each line saying where the value came from (for example `# from .github/workflows/ci.yml` or `# Trestle default`). Mark anything you are unsure of. Then ask, in one round, only about what needs a choice:

- each value you are unsure of or found more than one candidate for, with the candidates as options;
- `workspace`, if it is new;
- whether to try the commands now (recommended).

The developer may change any value. Values they don't mention are accepted as shown. If they already had a `.trestle.yml`, show only what would change.

## Step 4: Try the commands

Unless the developer said not to, run each command once so a broken one shows up now, not in the middle of a feature run:

- `test_command`: run each level as it would be run for the whole suite (with `{tests}` removed). If a command has `{tests}`, also run it once with one existing test filled in, chosen from a different module or package than the first one the build runs, and check that it runs that test and doesn't fail elsewhere. If the filtered run fails, remove `{tests}` from that command and say why. For a slow level (device or end-to-end tests), ask before running it, and offer to skip it.
- `check_command` and `coverage_command`: run each once.

A command that fails because of existing failing tests or lint problems still works; note the failures, they are the project's starting state. A command that can't run at all (not found, wrong task name, missing tool) is wrong: suggest a fix, and with the developer's OK try the fixed one. If it still can't run, leave that field out and say so.

Never install a tool, change a build file or fix the project's code to make a command run. Report it instead.

## Step 5: Write the file

Write `.trestle.yml` at the project root with the confirmed values, in the order shown in "The settings file", with the comments. Keep any setting or comment the developer added that you don't know.

Then tell the developer, in a few lines:

- the file was written, and which values came from the project and which are defaults;
- which commands worked, which failed with existing problems, and which were left out;
- that they can edit the file any time or run setup again;
- that the file belongs in git, so everyone working on the project shares it, and that they should commit it;
- the next step: write a spec (`spec-writing`) or build a feature end to end (`build-feature`).

Don't commit the file yourself.

## Rules

- Write only `.trestle.yml`. Never change build files, CI config, agent instruction files or the project's code.
- Never install a tool or add a dependency.
- Never write a value the developer didn't see. Leave a field out rather than guess.
- Never overwrite an existing setting without the developer's OK.
