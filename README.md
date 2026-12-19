# Trestle

Spec-driven, test-first development for coding agents, built for [Claude Code](https://code.claude.com) first.

Trestle helps you build software in a fixed order: write a detailed spec where every rule has a stable ID (like `REQ-AUTH-003`), design the tests from that spec, write tests that fail for the right reason, then implement until they pass without touching the tests. A verifier checks the result against every rule. It works with any language or stack.

> **Status:** 1.0.0, the first stable release. See the [changelog](CHANGELOG.md).

## Quick start

Install in Claude Code:

```
/plugin marketplace add remi-naz/plugin-basket
/plugin install trestle@plugin-basket
```

Then, in your project:

```
/trestle:setup
/trestle:build-feature the login screen
```

`setup` looks at your project and proposes its settings: where specs go, how tests, lint and coverage run. `build-feature` then walks one feature from spec to verified code, stopping only when it needs you to approve or decide something.

You can also run each stage on its own; see [Commands](#commands).

## How it works

```mermaid
flowchart LR
  S[Spec<br/>you approve] --> P[Test plan<br/>you approve]
  P --> T[Tests<br/>failing for the right reason]
  T --> I[Implementation<br/>tests pass, no test changed]
  I --> V[Verification<br/>every spec ID checked]
```

1. **Spec.** You describe the feature; Trestle interviews you and writes a spec where every rule has an ID and is worded so it can be checked. Nothing is built from a spec you haven't approved.
2. **Test plan.** Every spec ID gets at least one test (or a "checked by hand" entry), with a level, Given/When/Then and test data. You approve it.
3. **Tests.** Real test code in your project's frameworks, named with the IDs they cover, run until each one fails for the right reason: a failed assertion, not a compile error.
4. **Implementation.** Code until the tests pass. The implementer never edits a test, and `build-feature` proves it.
5. **Verification.** A read-only check of the code and tests against every spec ID.

Alongside specs, a project can keep its own **standards**: development standards, architecture rules or any other kind, each rule with an ID like `DEV-12` or `ARCH-03`. Trestle ships no opinions about how code should be written; it helps you write down your project's rules, and then every stage follows them and the verifier checks code against them.

Knowledge lives in skills. The agents (`test-designer`, `test-writer`, `implementer`, `spec-verifier`) are thin wrappers that run a skill in its own context and report back.

## Commands

| Command | What it does |
|---|---|
| `/trestle:setup` | Proposes every setting for the project and writes `.trestle.yml` |
| `/trestle:standards` | Writes, imports, checks or changes your project's development standards and architecture rules |
| `/trestle:spec-writing` | Writes or changes a spec with you |
| `/trestle:test-design` | Turns a spec into a test plan |
| `/trestle:test-writing` | Writes the tests from an approved plan |
| `/trestle:implementation` | Implements the feature until the tests pass |
| `/trestle:spec-verification` | Checks a built feature against its spec |
| `/trestle:build-feature` | Runs all of the above for one feature |

In other agents the same skills are named without the `trestle:` prefix (see [Other coding agents](#other-coding-agents)).

### Setting up a project

```
/trestle:setup
/trestle:setup check
```

Looks at your build files, scripts, CI config and readme once, and proposes a value for every setting with where it found it, for example `unit: npx vitest run {tests}  # from .github/workflows/ci.yml`. You confirm or change each. It tries every command so a broken one shows up now (including a test filter, which it leaves out where it would break a build split into modules), then writes `.trestle.yml`. It never changes your build files or installs anything. Run it again to review or change settings; `check` only shows and tests the current ones.

Setup is optional: every other command fills in a missing setting the first time it needs one.

### Writing your project's standards

```
/trestle:standards
```

Writes down the rules every change in your project must follow, each with a stable ID: development standards (`DEV-`: style, naming, errors, tests, git), architecture rules (`ARCH-`: layers, modules, data flow, dependency injection) and any other kind you want, such as `UI-` or `SEC-`. It reads your code first and suggests rules that match what the code already does, and writes only the rules you accept. Docs that already have IDs (`**DEV-12** Never commit secrets ...`) are used as they are; docs without IDs can be turned into rules with IDs, leaving the originals alone. IDs are never renumbered or reused, and a rule you drop is marked *(retired)* and kept.

`/trestle:standards check docs/standards` reviews existing docs without changing them and reports what is wrong: duplicate or missing IDs, rules in the wrong numbering block, references to IDs that don't exist, rules that contradict each other (across docs too), repeats, vague or uncheckable wording, and rules naming files or libraries the project no longer has. Each problem comes with a suggested fix; say "fix all" or "fix 2 and 5" and it makes them one at a time. It can also search the code for places that break the hard rules.

The docs are listed under `standards` in `.trestle.yml`. The test designer and test writer follow the testing rules, the implementer follows every rule, and the verifier fails a feature that breaks a "must" or "never" rule (a "prefer" rule is a warning). An exception needs your OK and is recorded with the rule ID. No agent ever edits a standards doc.

### Writing a spec

```
/trestle:spec-writing
/trestle:spec-writing quick
/trestle:spec-writing docs/specs/auth/login.md
```

Start by describing what you want to spec. Claude then interviews you, writing the spec as it goes. Thorough mode is the default; add `quick` for a lighter first pass. Specs are saved to `docs/specs/<area>/<name>.md` by default. Vague words like "fast" or "handles errors gracefully" are turned into rules you can check. When there are no open questions left, you approve it in your own words.

### Designing the tests

```
/trestle:test-design docs/specs/auth/login.md
```

Turns a spec into a test plan saved next to it as `login.testplan.md`. Every test has an ID like `T-AUTH-007`, the spec IDs it covers, a level (unit, integration, end-to-end), a priority, Given/When/Then, what to fake and the test data. Every spec rule is covered by a test or by a "checked by hand" entry. Problems in the spec (contradictions, gaps) are listed at the top of the plan; the spec itself is never edited. You approve the plan before tests are written.

Run it in your session to answer its questions as it goes, or hand an existing spec to the `trestle:test-designer` agent, which writes the plan and returns its questions and spec problems. Without a spec, use the skill in your session: it reads the code and asks you to confirm each behavior.

### Writing the tests

```
/trestle:test-writing docs/specs/auth/login.testplan.md
```

Turns an approved test plan into real test code, in your project's own frameworks, folders and naming. Every test is named with its test ID and the spec IDs it covers, like `T-AUTH-004 VAL-AUTH-002 rejects a password shorter than 8 characters`, so you can search for any rule. Tests are written in batches (unit, then integration, then end-to-end), run, and fixed until each one fails for the right reason: a failed assertion or a "not implemented" stub, never a compile error or a crash in setup. In compiled languages it adds only the smallest stubs the tests need, marked `Trestle stub`, for the implementer to replace. A planned test it can't write is skipped and reported with a suggested fix; the plan and spec are never edited.

Run it in your session, or hand an approved plan to the `trestle:test-writer` agent, which returns the red state, skipped tests and stubs.

### Implementing the feature

```
/trestle:implementation docs/specs/auth/login.md
```

Builds the feature from its approved spec until the tests pass, and never edits, skips or weakens a test. It replaces every `Trestle stub`, builds exactly what the spec says (no extra behavior, no special cases for test data), and follows your project's layout. After its first full pass it gets at most 3 fix-and-rerun rounds, then stops and reports what still fails. A test that contradicts the spec is left failing and reported with a suggested fix. At the end it runs the full test suite, your lint, type and format checks, and line coverage against `coverage_target`, and checks that no test file changed. It never adds a dependency without asking, keeps changes outside the feature's area small and listed, and leaves everything uncommitted for you to review.

Run it in your session, or hand the spec to the `trestle:implementer` agent, which returns what passes, what still fails and why, and every file it changed.

### Verifying a feature against its spec

```
/trestle:spec-verification docs/specs/auth/login.md
```

Checks a built feature against its spec without changing anything. For every spec ID it reports the tests that cover it and whether they pass, and it reads the code itself: rules the code doesn't follow even where a test passes, tests that don't really check their rule, and behavior the spec never asked for. It also reports leftover stubs, changed test files, the project's checks and coverage against `coverage_target`. `build-feature` runs it at the end through the `trestle:spec-verifier` agent.

### Building a feature end to end

```
/trestle:build-feature docs/specs/auth/login.md
/trestle:build-feature the login screen
```

Runs the whole chain for one feature in your session. It stops only where you must decide: approving the spec, answering the test plan's questions and approving it, a dependency or a test that looks wrong, and the final commit. On your main branch it creates `trestle/<spec-name>`; set `workspace: worktree` to work in a separate git worktree instead, or `workspace: current` to stay on your branch. It never pushes to your main branch. After the implementer it proves no test file changed, restoring and sending the work back if one did. Each run keeps a short progress note next to the spec, `login.trestle-run.md`, so running it again picks up where it stopped. If you changed an approved spec, running it again updates only the affected tests and code. At the end, only when you say so, it marks the spec `implemented`, makes one commit and pushes the feature branch (never the main branch).

## Settings

Trestle keeps its project settings in one file, `.trestle.yml`, at your project root. `setup` writes it, the other commands add to it as they go, and you can edit it any time. Commit it so everyone on the project shares it.

```yaml
spec_dir: docs/specs          # where specs and test plans are saved
id_prefixes:                  # extra ID prefixes on top of the defaults
  A11Y: accessibility
standards:                    # your project's rule docs (see /trestle:standards)
  - file: docs/standards/development.md
    prefix: DEV
    title: Development standards
  - file: ARCHITECTURE.md
    prefix: ARCH
    title: Architecture rules
    numbering: blocks         # IDs grouped by section; default is sequential
coverage_target: 80           # % of lines in new or changed code covered by tests
test_command:                 # per level; {tests}, if present, is replaced by test files or names
  unit: ./gradlew testDebugUnitTest --continue   # no {tests}: a filter breaks multi-module builds
  integration: ./gradlew connectedDebugAndroidTest
check_command:                # the project's other checks
  lint: ./gradlew lintDebug
  typecheck: ./gradlew compileDebugKotlin
coverage_command: ./gradlew koverXmlReport
workspace: branch             # build-feature: branch | worktree | current
```

Every field is optional; a missing one is asked for or found when it is first needed.

## The spec format

A spec is one Markdown file with YAML frontmatter, saved at `<spec_dir>/<area>/<name>.md`, with images in an optional `<name>.assets/` folder next to it.

- **Frontmatter:** `title`, `type`, `area`, `area_code`, `status`, `version`, `owner`, `related`, `created`, `updated`, `approved`.
- **Every spec has:** Purpose, Scope, Out of scope, Glossary, Requirements, Non-functional (performance, accessibility, security and privacy, translations, analytics, offline; each with rules or a "not applicable, because" line), Open questions, Accepted risks and Changelog.
- **Plus sections for its type.** A feature flow adds preconditions, the flow with a Mermaid diagram, states, transitions, validations, error cases, UI, data and copy. Types: feature flow, screen/navigation flow, API endpoint, data model, design system.
- **Status:** `draft` → `approved` (only by you, in your own words, with no open questions left) → `implemented` (set by `build-feature` at the end) → `deprecated`.
- **Changes:** changing an approved spec bumps its version (minor for added or clarified rules, major for changed or removed behavior), logs every ID added, changed or removed, and sends it back to draft until you approve it again.
- **Cross-references:** listed under `related`, and inline as `UI-DS-004 (design-system/buttons.md)`.

The test plan sits next to the spec as `<name>.testplan.md`, with its own frontmatter (`spec`, `spec_version`, `status`: draft, approved or outdated) and a coverage table mapping every spec ID to its tests.

## The ID scheme

Every rule in a spec starts with an ID: `<PREFIX>-<AREA>-<NNN>`, for example `VAL-AUTH-002`.

| Prefix | Used for |
|---|---|
| `REQ` | Functional requirements |
| `VAL` | Input validations |
| `ERR` | Error cases |
| `STATE` | States and transitions |
| `UI` | Visible UI rules |
| `PERF` | Performance |
| `SEC` | Security and privacy |

Your project can add its own, like `A11Y` for accessibility, saved under `id_prefixes`. Project-wide rules such as `DEV-12` have no area code; they live in your [standards](#writing-your-projects-standards), not in specs. `AREA` is the spec's `area_code` (like `AUTH`), and numbers count up per prefix and area.

An ID is never reused or renumbered. A dropped rule is struck through and marked `Removed in vX.Y`, so tests and code that cite it stay valid. Tests get their own IDs, `T-<AREA>-<NNN>`, and carry the spec IDs they cover in their names, so a search for `VAL-AUTH-002` finds the rule, its tests and the verifier's verdict.

## Worked example: a sign-in screen

The [`examples/`](examples) folder holds a finished spec and test plan for "Sign in with email". Here is how they come about with `build-feature`.

1. **You start it.** `/trestle:build-feature sign in with email`. Trestle finds no spec, so it asks you to describe the feature, then interviews you: what happens on a wrong password, how long before a request times out, whether a second tap on Sign in sends twice, whether the error may reveal that an email has no account. Each answer becomes a rule, like `VAL-AUTH-003 Password: at least 8 characters, checked on tap of Sign in, message "Password must be at least 8 characters"`. When nothing is open, you say "approved" and the spec becomes [`login.md`](examples/auth/login.md) 1.0, with 19 IDs.
2. **The test plan.** The test designer maps every ID to tests: eleven unit tests on the sign-in logic with a fake server, one integration test on the real screen, one end-to-end happy path, and a screen-reader check by hand for `UI-AUTH-002`. Boundaries are explicit: a 7-character password fails, 8 passes; 14.9 seconds is still sending, 15 is a timeout. You approve [`login.testplan.md`](examples/auth/login.testplan.md).
3. **The tests.** On a new branch, `trestle/login`, the test writer writes tests named like `` `T-AUTH-003 VAL-AUTH-003 rejects a 7-character password` ``. In Kotlin it adds a stub `SignInViewModel` whose functions throw "not implemented" so the tests compile, then runs them: all 13 tests fail on assertions or the stub, none on a compile error.
4. **The implementation.** The implementer replaces the stubs and builds the logic and screen until all tests pass, then runs the full suite, lint and coverage (say 91% of new lines against a target of 80). `build-feature` compares every test file with the snapshot it took after step 3: none changed.
5. **Verification.** The verifier reports 18 IDs verified and `UI-AUTH-002` to check by hand, and flags nothing the spec didn't ask for.
6. **Commit.** You check the screen reader by hand and say "commit". Trestle marks the spec `implemented` and makes one commit with the spec, plan, tests, code and progress note, then pushes `trestle/login-flow`. You open the pull request yourself.

## Optional Claude Code hooks

In Claude Code, Trestle also installs hooks that turn some of its rules into hard checks, and one that helps you pick up where you left off. They are extra: the skills follow the same rules on their own, and other agents never load the hooks (the hook file is named only in `.claude-plugin/plugin.json`).

- **Tests stay put while implementing.** The `implementer` agent can't edit a test file: one listed in the run's progress note, or one whose path looks like a test (`test/`, `src/androidTest/`, `*Test.kt`, `*.test.ts`, `test_*.py` and similar). While a run is in its implementation stage, other agents can't edit the recorded test files either, and in your own session Claude asks you first.
- **The implementer's work is checked when it finishes.** When the `implementer` agent stops, the hook compares the recorded test files with their snapshots in the progress note. If one changed or is gone, it sends the agent back once to restore it and fix the code instead. `build-feature` still runs its own check afterwards.
- **Approved specs don't drift.** An `approved` or `implemented` spec can only be edited in a way that changes its status (back to `draft`, or on to `implemented` or `deprecated`) or touches nothing but its Changelog section. Anything else is refused with a note to go through the spec-writing skill.
- **Specs, plans and progress notes stay in your hands.** Trestle's agents can't edit a spec or a progress note, and can't set a spec or test plan to `approved`: only you approve, in your own session. An approved test plan is guarded like an approved spec: only a status change or a Changelog entry.
- **Nothing is pushed to the main branch.** In a Trestle project, a `git push` that would reach `main`, `master` or the remote's default branch is refused, and Trestle's agents can't commit, push, switch branches, reset or stash at all. `build-feature` commits and pushes the feature branch itself, at the end.
- **Unfinished runs are noticed.** When a session starts, a hook looks for progress notes that aren't `done` and tells Claude which feature stopped at which stage, so it can offer to continue with `build-feature`. It says nothing when no run is in progress, and it never starts anything on its own.

The hooks read `spec_dir` from `.trestle.yml` and do nothing in a project without it. They need `python3` (standard library only) and `git`, and do nothing if `python3` is missing. If a hook can't read something, it lets the action through rather than block you.

## Other coding agents

The skills use the open [Agent Skills](https://agentskills.io) format, so the same `skills/` folder works in other agents. Packaging for these is included but **not yet tested**:

- **Codex:** `codex plugin marketplace add remi-naz/plugin-basket`, then install Trestle from the plugin browser. Uses `.codex-plugin/plugin.json`.
- **Gemini CLI:** `gemini extensions install https://github.com/remi-naz/trestle`. Uses `gemini-extension.json` and `GEMINI.md`. Gemini CLI may also try to load the files in `agents/`, which are written for Claude Code; if it complains about them, the skills still run every stage in your session.
- **Cursor, Copilot and others** that read Agent Skills: copy or link the folders in `skills/` into the agent's skills folder.

Without Claude Code's agents, `build-feature` runs each stage's skill in your session instead of delegating it. The [optional hooks](#optional-claude-code-hooks) are Claude Code only; the skills enforce the same rules without them.

## Releases

Trestle uses [semantic versioning](https://semver.org) and records every release in [`CHANGELOG.md`](CHANGELOG.md). Each release is tagged `vX.Y.Z`, and the plugin-basket marketplace points at the latest tag, so installs change only on a release. Each release is its own pull request that bumps the version in every manifest and updates the changelog and docs. To update in Claude Code, run `/plugin marketplace update plugin-basket`.

## License

MIT. See [LICENSE](LICENSE).
