# Changelog

All notable changes to Trestle. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/). Trestle stays below 1.0.0 until it has been used end to end on a real project.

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

[0.6.0]: https://github.com/remi-naz/trestle/releases/tag/v0.6.0
