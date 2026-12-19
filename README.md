# Trestle

Spec-driven, test-first development for [Claude Code](https://code.claude.com).

Trestle helps you build software in a fixed order: write a detailed spec where every rule has a stable ID (like `REQ-AUTH-003`), design the tests from that spec, write tests that fail for the right reason, then implement until they pass without touching the tests. It works with any language or stack. The skills use the open [Agent Skills](https://agentskills.io) format, so they are meant to work in other coding agents too (Codex, Gemini CLI, Cursor and more); Claude Code is supported first.

> **Status:** early development. The spec writer, test designer and test writer are ready to try; the rest is not built yet.

## Install

```
/plugin marketplace add remi-naz/plugin-basket
/plugin install trestle@plugin-basket
```

## Writing a spec

```
/trestle:spec-writing
/trestle:spec-writing quick
/trestle:spec-writing docs/specs/auth/login.md
```

Start by describing what you want to spec. Claude then interviews you, writing the spec as it goes. Thorough mode is the default; add `quick` for a lighter first pass. Specs are saved to `docs/specs/<area>/<name>.md` by default. On first use Trestle asks where to save them and creates a small `.trestle.yml` settings file at your project root, which you can edit any time:

```yaml
spec_dir: docs/specs
id_prefixes:
  DEV: development standard
coverage_target: 80   # % of lines in new or changed code
test_command:         # added by the test writer; {tests} is replaced by test files or names
  unit: ./gradlew testDebugUnitTest --tests {tests}
```

Templates: feature flow, screen/navigation flow, API endpoint, data model, design system. Every rule gets an ID like `REQ-AUTH-003` (prefixes REQ, VAL, ERR, STATE, UI, PERF, SEC, plus any your project adds).

## Designing the tests

```
/trestle:test-design docs/specs/auth/login.md
```

Turns a spec into a test plan saved next to it as `login.testplan.md`. Every test has an ID like `T-AUTH-007`, the spec IDs it covers, a level (unit, integration, end-to-end), a priority, Given/When/Then, what to fake and the test data. Every spec rule is covered by a test or by a "checked by hand" entry. Problems in the spec (contradictions, gaps) are listed at the top of the plan; the spec itself is never edited. You approve the plan before tests are written.

Run it in your session to answer its questions as it goes, or hand an existing spec to the `trestle:test-designer` agent, which writes the plan and returns its questions and spec problems. Without a spec, use the skill in your session: it reads the code and asks you to confirm each behavior.

## Writing the tests

```
/trestle:test-writing docs/specs/auth/login.testplan.md
```

Turns an approved test plan into real test code, in your project's own frameworks, folders and naming. Every test is named with its test ID and the spec IDs it covers, like `T-AUTH-004 VAL-AUTH-002 rejects a password shorter than 8 characters`, so you can search for any rule. Tests are written in batches (unit, then integration, then end-to-end), run, and fixed until each one fails for the right reason: a failed assertion or a "not implemented" stub, never a compile error or a crash in setup. In compiled languages it adds only the smallest stubs the tests need, marked `Trestle stub`, for the implementer to replace. A planned test it can't write is skipped and reported with a suggested fix; the plan and spec are never edited.

Run it in your session, or hand an approved plan to the `trestle:test-writer` agent, which returns the red state, skipped tests and stubs.

## Planned components

| Component | Kind | What it does |
|---|---|---|
| `spec-writing` | Skill | Works with you to write a spec with stable IDs and testable language |
| `test-design` | Skill + agent | Turns a spec into a test plan mapped to spec IDs |
| `test-writer` | Agent | Writes the tests and proves they fail for the right reason |
| `implementer` | Agent | Implements the feature until the tests pass, never editing tests |
| `build-feature` | Skill | Runs the whole chain in your session |
| `spec-verifier` | Agent (optional) | Checks every spec ID is covered by a test |

## License

MIT. See [LICENSE](LICENSE).
