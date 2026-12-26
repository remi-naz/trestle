# Changelog

All notable changes to Trestle. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/). From 1.0.0 on, every release comes in its own pull request that bumps the version and updates these docs.

## [1.2.0] - 2026-12-26

### Added
- Optional Claude Code hook: a hand edit of `.trestle.yml`, a standards doc or a file in the spec folder, made before any Trestle skill was used in the session, is sent back once with the skill to use. Asking for a plain edit still works.
- Tech specs have a Screens section, where each screen gets a Components table: every component it uses and whether it is the platform's, shared from the project (as is, changed or new), custom-built, from a library, or a kind you name. You confirm the sources while the tech spec is written. A Shared components section describes the shared ones the feature adds or changes. The test designer, implementer and verifier use both. Existing tech specs stay valid without them.

### Changed
- For maintainers: a manual `Release` workflow bumps the version and closes the changelog in a pull request, merges it, tags the release and moves the plugin-basket pin. See `.github/RELEASING.md`.
- `evals/`: 80 plain-words prompts and a script that runs them through the real `claude` CLI and reports which skill was picked, to check descriptions and the hook after any change. No skill reads it.
- The standards, setup, test-design and spec-verification skills describe more of the ways people ask for them, such as one-line rule changes, "from now on" rules, changing one setting, "what should we test" and "does the code match what we agreed", so Claude picks them more often.

## [1.1.0] - 2026-12-25

Optional technical specs, and tests that fail on behavior rather than on stubs that throw. Existing projects and specs keep working unchanged.

### Added
- `tech-spec-writing` skill: writes an optional technical spec with you, one per platform, saved next to the spec as `<name>.<platform>.tech.md`. It settles code structure before the tests are written (for Android, for example: the ViewModel's state, actions and events, repository interfaces, tables, DAOs, migrations, preferences, navigation, dependency injection and file locations). Every part has a `TECH-<AREA>-NNN` ID.
- `build-feature` asks once per feature whether to write a tech spec. New setting `tech_specs: suggest | off`.
- Before implementing, Trestle confirms with you once which tech spec to build to, or asks whether there is one to refer to when it finds none.
- An example tech spec, `examples/auth/login.android.tech.md`.

### Changed
- Test stubs do nothing instead of throwing: action methods have an empty body and state holds a plain initial value, so tests reach their assertions and fail there. Only functions that must return a result still throw "not implemented", or return a marked placeholder in languages where that error would end the whole test run.
- Tests that pass before the feature is built are listed as "passes already" with the reason, never counted as failing, and the verifier looks at them more closely.
- When a feature has a tech spec, the test designer and test writer take names and signatures from it, the implementer builds to it and may add the libraries it lists, and the verifier reports every difference. Features without one work as before.
- The data model template covers what must happen to saved data. Tables, columns, indexes and migration steps go in the tech spec. Existing specs stay valid.
- The Claude Code hooks guard tech specs like specs: agents can't edit them, and an approved one changes only through its status or Changelog.

## [1.0.0] - 2026-12-19

First stable release. From here on, breaking changes to skills, agents or `.trestle.yml` need a new major version.

### Added
- `standards` skill: writes, imports, checks or changes a project's own development standards, architecture rules and any other kind of rule, each with a stable ID like `DEV-12`, registered under `standards` in `.trestle.yml`. Trestle ships no rules of its own. `check` reviews existing docs read-only, reports problems with suggested fixes, and fixes them on request.
- Optional Claude Code hooks (`hooks/claude-code.json`, named only in `.claude-plugin/plugin.json`): the implementer agent can't edit test files, its work is checked against the test-file snapshots when it stops, approved specs and test plans can only change through a status change or a Changelog entry, agents can't edit specs or progress notes or approve anything, nothing is pushed to the main branch and agents can't commit or move branches, and a new session is told about any unfinished `build-feature` run. Other agents don't load them, and the skills' own rules are unchanged.

### Changed
- The test designer, test writer and implementer follow the project's standards, and the verifier checks new and changed code against them: a broken "must" or "never" rule fails the feature unless you approve an exception, which `build-feature` records in the progress note.
- `setup` proposes `standards` entries for rule docs it finds with IDs.
- `build-feature` pushes the feature branch after its final commit (on the same OK), never the main branch.
- Version 1.0.0 in every manifest (Claude Code, Codex, Gemini CLI).

### Fixed
- `workspace: worktree` now branches from the latest main branch instead of the current commit.
- `setup` adds a test filter (`{tests}`) only where it works for the whole project, and tests it; builds split into modules or packages get the whole-suite command.
- The test writer, implementer and verifier always run `test_command` from `.trestle.yml` as written, never a narrower command.
- The implementer and test writer use git only to read: no `stash`, `checkout`, `reset` or commits.
- Approving a test plan or spec updates its summary and notes, so nothing still says "draft".

## [0.6.0] - 2026-12-19

### Added
- `setup` skill: looks at a project once, proposes every `.trestle.yml` setting with where it came from, tries the commands, and writes only what you confirm.
- Codex plugin manifest (`.codex-plugin/plugin.json`) and Gemini CLI extension (`gemini-extension.json`, `GEMINI.md`). Not yet tested in those tools.
- `examples/`: an approved spec and its approved test plan.
- GitHub Actions workflow that validates the plugin on every pull request.
- This changelog, and a full README guide with a worked example.

## 0.5.0 - 2026-12-19

### Added
- `build-feature` skill: runs spec, test plan, tests, implementation and verification for one feature, stopping only for your approvals and the final commit. Resumable through a `<spec-name>.trestle-run.md` progress note.
- `spec-verification` skill and `spec-verifier` agent: check built code and tests against every spec ID, read-only.
- `workspace` setting: `branch`, `worktree` or `current`.

## 0.4.0 - 2026-12-19

### Added
- `implementation` skill and `implementer` agent: implement from an approved spec until the tests pass, never editing tests, with at most 3 fix-and-rerun rounds.
- `check_command` and `coverage_command` settings.

## 0.3.0 - 2026-12-19

### Added
- `test-writing` skill and `test-writer` agent: write tests from an approved plan and prove they fail for the right reason, with marked stubs in compiled languages.
- `test_command` setting.

## 0.2.0 - 2026-12-19

### Added
- `test-design` skill and `test-designer` agent: turn a spec into a test plan with 100% spec ID coverage.
- `coverage_target` setting.

## 0.1.0 - 2026-12-19

### Added
- `spec-writing` skill with templates for feature flow, screen flow, API endpoint, data model and design system.
- `.trestle.yml` project settings file.

[1.2.0]: https://github.com/remi-naz/trestle/releases/tag/v1.2.0
[1.1.0]: https://github.com/remi-naz/trestle/releases/tag/v1.1.0
[1.0.0]: https://github.com/remi-naz/trestle/releases/tag/v1.0.0
[0.6.0]: https://github.com/remi-naz/trestle/releases/tag/v0.6.0
