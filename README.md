# Trestle

Spec-driven, test-first development for [Claude Code](https://code.claude.com).

Trestle helps you build software in a fixed order: write a detailed spec where every rule has a stable ID (like `REQ-AUTH-003`), design the tests from that spec, write tests that fail for the right reason, then implement until they pass without touching the tests. It works with any language or stack. The skills use the open [Agent Skills](https://agentskills.io) format, so they are meant to work in other coding agents too (Codex, Gemini CLI, Cursor and more); Claude Code is supported first.

> **Status:** early development. Every stage and the `build-feature` command are ready to try; setup and wider packaging come next.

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
check_command:        # added by the implementer: the project's other checks
  lint: ./gradlew lintDebug
coverage_command: ./gradlew koverXmlReport
workspace: branch    # build-feature: branch | worktree | current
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

## Implementing the feature

```
/trestle:implementation docs/specs/auth/login.md
```

Builds the feature from its approved spec until the tests pass, and never edits, skips or weakens a test. It replaces every `Trestle stub`, builds exactly what the spec says (no extra behavior, no special cases for test data), and follows your project's layout. After its first full pass it gets at most 3 fix-and-rerun rounds, then stops and reports what still fails. A test that contradicts the spec is left failing and reported with a suggested fix. At the end it runs the full test suite, your lint, type and format checks, and line coverage against `coverage_target`, and checks that no test file changed. It never adds a dependency without asking, keeps changes outside the feature's area small and listed, and leaves everything uncommitted for you to review.

Run it in your session, or hand the spec to the `trestle:implementer` agent, which returns what passes, what still fails and why, and every file it changed.

## Building a feature end to end

```
/trestle:build-feature docs/specs/auth/login.md
/trestle:build-feature the login screen
```

Runs the whole chain for one feature in your session: spec, test plan, tests, implementation and verification. It stops only where you must decide: approving the spec, answering the test plan's questions and approving it, a dependency or a test that looks wrong, and the final commit. On your main branch it creates `trestle/<spec-name>`; set `workspace: worktree` in `.trestle.yml` to work in a separate git worktree instead, or `workspace: current` to stay on your branch. It never pushes. After the implementer it proves no test file changed, restoring and sending the work back if one did. Each run keeps a short progress note next to the spec, `login.trestle-run.md`, so running it again picks up where it stopped. If you changed an approved spec, running it again updates only the affected tests and code. At the end it marks the spec `implemented` and makes one commit, only when you say so.

## Verifying a feature against its spec

```
/trestle:spec-verification docs/specs/auth/login.md
```

Checks a built feature against its spec without changing anything. For every spec ID it reports the tests that cover it and whether they pass, and it reads the code itself: rules the code doesn't follow even where a test passes, tests that don't really check their rule, and behavior the spec never asked for. It also reports leftover stubs, changed test files, the project's checks and coverage against `coverage_target`. `build-feature` runs it at the end through the `trestle:spec-verifier` agent.

## Components

| Component | Kind | What it does |
|---|---|---|
| `spec-writing` | Skill | Works with you to write a spec with stable IDs and testable language |
| `test-design` | Skill + agent | Turns a spec into a test plan mapped to spec IDs |
| `test-writer` | Agent | Writes the tests and proves they fail for the right reason |
| `implementer` | Agent | Implements the feature until the tests pass, never editing tests |
| `build-feature` | Skill | Runs the whole chain in your session |
| `spec-verification` | Skill + agent | Checks the code and tests against every spec ID |

## License

MIT. See [LICENSE](LICENSE).
