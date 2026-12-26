# Decisions

Every product decision for Trestle, with the question, the answer, the date and any reasoning given.
Re-read this file at the start of each phase. When a decision changes, update the entry and note the change.

## Phase 0: scope, identity and environment

### D-001 Plugin name
- **Question:** What should the plugin be called?
- **Answer:** Trestle. Plugin and marketplace id `trestle`, display name "Trestle". Replaces the `devflow` placeholder from the plan.
- **Date:** 2026-12-19

### D-002 Hosting
- **Question:** Which GitHub account hosts it? Public or private?
- **Answer:** The user's own GitHub account (`remi-naz`), public repository. Repo name `trestle` (confirmed): install with `/plugin marketplace add remi-naz/trestle`.
- **Date:** 2026-12-19
- **Changed 2026-12-19:** Trestle is now listed in a separate marketplace repo, `remi-naz/plugin-basket` (marketplace name `plugin-basket`), so future plugins can share it. Install with `/plugin marketplace add remi-naz/plugin-basket`, then `/plugin install trestle@plugin-basket`. Trestle's own `marketplace.json` was removed.

### D-003 Audience
- **Question:** Who will use it?
- **Answer:** Built for the user personally. Public so anyone can use it, and a few friends might. Personal, not work related.
- **Date:** 2026-12-19
- **Implication:** Defaults can be opinionated toward the user's workflow, but docs must be good enough for a stranger to install and use it.

### D-004 Stacks and project types
- **Question:** Which languages, frameworks, test runners and project types?
- **Answer:** Mostly Android, sometimes backend. The plugin must stay fully stack-agnostic and usable for any project the user starts.
- **Date:** 2026-12-19
- **Implication:** No stack-specific logic in skills. Test commands, folders and frameworks are read from the project (CLAUDE.md) or asked once. Compiled languages like Kotlin must be handled generically (e.g. stubs so red-phase tests compile).

### D-005 Interactive vs. delegated split
- **Question:** Use the plan's split (section 3.1), or make the Spec and TDD experts subagents too?
- **Answer:** Approved as proposed. Spec writing is a main-session skill; test design is a skill plus an agent; test writer and implementer are agents; the orchestrator is a main-session skill; the spec verifier is an optional agent.
- **Date:** 2026-12-19

### D-006 Models per role
- **Question:** Model preferences per role? Cost limits?
- **Answer:** By default, `sonnet` for the narrow agents (test writer, implementer) and `opus` for the designers (test designer, and spec verifier unless decided otherwise). No cost limits stated.
- **Date:** 2026-12-19

### D-007 Test bed and prior art
- **Question:** Is there a project to test on? Any prior art or templates?
- **Answer:** The user has test-bed projects (Android projects BareMinimum and Oar). No spec templates or prior art to base this on.
- **Date:** 2026-12-19

### D-008 License
- **Question:** Which license?
- **Answer:** MIT. The user had no preference and asked Claude to pick; MIT is the simplest permissive license and fits a public personal project.
- **Date:** 2026-12-19

### D-009 Commit identity
- **Question:** Which identity should commits use?
- **Answer:** The same as the user's personal projects (BareMinimum, Oar): `Ridill <69680701+remi-naz@users.noreply.github.com>`, set in this repo's local git config. Never the global work email. Author name in the manifests is also "Ridill".
- **Date:** 2026-12-19

## Phase 1: spec writer

Answers given 2026-12-19. D-018 to D-027 were Claude's suggestions; the user approved all of them on 2026-12-19.

### D-010 How a spec session starts
- **Question:** Should the spec writer lead with questions, or should the developer give context first?
- **Answer:** Context first. The developer describes the feature flow or spec they are building, then Claude digs in with questions.
- **Date:** 2026-12-19

### D-011 Interview depth
- **Question:** Exhaustive by default, fast-then-iterate, or a quick and a thorough mode?
- **Answer:** Offer a quick mode and a thorough mode. Thorough is the default, because specs should be as detailed as possible.
- **Date:** 2026-12-19

### D-012 Spec types in v1
- **Question:** Which spec types need templates in v1?
- **Answer:** Feature flow, screen/navigation flow, API endpoint, data model and design system, plus the shared core. Others (theme, state machine, etc.) can be added later. The user accepted Claude's suggested set.
- **Date:** 2026-12-19

### D-013 ID scheme
- **Question:** Is `PREFIX-AREA-NNN` good, and with which prefixes?
- **Answer:** Yes, with REQ, VAL, ERR, STATE, UI, PERF and SEC. The skill also asks the developer whether the project needs other prefixes; the user has used ones like `DEV-XX` for development standards.
- **Date:** 2026-12-19

### D-014 Spec location
- **Question:** Where should specs live?
- **Answer:** Default `docs/specs/<area>/<name>.md`, with the test plan next to it as `<name>.testplan.md`. The save directory must be changeable per project.
- **Date:** 2026-12-19

### D-015 Template structure
- **Question:** Does the user have a preferred spec structure, or should Claude propose one per type?
- **Answer:** No prior art (D-007), so Claude proposes one per type for review: a shared core (Purpose, Scope, Out of scope, Glossary, Requirements, Non-functional, Open questions, Accepted risks, Changelog) plus type sections.
- **Date:** 2026-12-19

### D-016 Extra ID prefixes are saved per project
- **Question:** Where do project-specific prefixes like `DEV` live?
- **Answer:** Claude offers to save them in the project's CLAUDE.md as `Trestle ID prefixes: DEV=development standard, ...`.
- **Changed 2026-12-19:** saved under `id_prefixes` in `.trestle.yml` instead (see D-018).
- **Date:** 2026-12-19 (follows from D-013 and D-018)

### D-017 IDs are never reused
- **Question:** What happens to an ID when its rule is removed?
- **Answer:** It is struck through and marked `Removed in vX.Y`, never renumbered or reused, so tests and code that cite it stay valid.
- **Date:** 2026-12-19 (follows from D-013)

### D-018 Where the spec directory setting lives
- **Question:** How is the save directory configured per project?
- **Answer:** One line in the project's CLAUDE.md: `Trestle spec directory: docs/specs`. On first use Claude asks and offers to add it. The developer changes it by editing the line or telling Claude. Phase 6 (`setup`) may revisit this.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19
- **Changed 2026-12-19:** Replaced by a single tool-neutral settings file, `.trestle.yml` at the project root (`spec_dir`, `id_prefixes`). The user did not want Trestle searching CLAUDE.md, AGENTS.md, GEMINI.md and so on. If the file is missing, Trestle asks the developer and creates it. Phase 6 (`setup`) can add more fields to it (test command, test folder).

### D-019 Spec lifecycle
- **Question:** Which statuses, and how is approval recorded?
- **Answer:** draft, approved, implemented, deprecated. Only the developer approves, in their own words in the session; Claude writes the status, version and date into the spec's frontmatter and changelog.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-020 Open questions and approval
- **Question:** Do unresolved open questions block approval?
- **Answer:** Yes, unless the developer explicitly accepts one as a risk; it then moves to an Accepted risks section with the reason and date.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-021 Changing an approved spec
- **Question:** How do changes to an approved spec work?
- **Answer:** The version is bumped (minor for added or clarified rules, major for changed or removed behavior), a changelog line lists every ID added, changed or removed, and the spec goes back to draft until re-approved. Later phases use that list to update tests.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-022 Cross-references
- **Question:** Should specs reference each other, and how?
- **Answer:** Yes. A `related` list in the frontmatter, and inline references by ID and file, like `UI-DS-004 (design-system/buttons.md)`.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-023 UI in specs
- **Question:** How should specs handle UI?
- **Answer:** Always a written description per state. Figma links or screenshots when available, saved in `<name>.assets/` next to the spec. Text sketches when layout matters and there is no design.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-024 Non-functional requirements
- **Question:** Always include performance, accessibility, security, translations, analytics?
- **Answer:** Thorough mode asks about each (plus offline and sync); quick mode only where clearly relevant. Areas that don't apply get one "not applicable, because ..." line so nothing is skipped silently.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-025 Reading the codebase
- **Question:** Should the spec writer read existing code?
- **Answer:** Yes, to reuse names, find conflicts and related specs. The spec still describes behavior, not implementation.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-026 Scope push-back
- **Question:** Should it suggest splitting big specs? What is too big?
- **Answer:** Yes, when a spec covers more than one user goal or passes about 40 rules. The developer decides.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-027 Spec format
- **Question:** Markdown only? Frontmatter? Tables or diagrams?
- **Answer:** Markdown with YAML frontmatter (title, type, area, area_code, status, version, owner, related, created, updated, approved), tables for states, transitions, validations and errors, and Mermaid for flows, state machines and entity diagrams. One file per spec, with an optional `.assets` folder.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-028 Work with any coding agent
- **Question:** Should Trestle work only in Claude Code, or with other agents too?
- **Answer:** It should work with Codex, Gemini CLI and any other agent, not just Claude Code. Claude Code stays the first target.
- **Date:** 2026-12-19
- **Implication:** Skills follow the open Agent Skills format (agentskills.io) and use only its common frontmatter (`name`, `description`), no Claude-only fields like `argument-hint` and no `$ARGUMENTS`. Project settings live in one tool-neutral file, `.trestle.yml` (D-018). Knowledge lives in skills so the whole workflow can run inline in any agent; agent files (test writer, implementer) are thin per-tool wrappers. Packaging for each tool (Claude Code plugin, Codex plugin, Gemini CLI extension) is added in Phase 6, all listed from `remi-naz/plugin-basket`.

## Phase 2: test designer

Answers given 2026-12-19. The user accepted all of Claude's suggested defaults for questions 26 to 33.

### D-029 What a test entry contains
- **Question:** What does a good test plan look like?
- **Answer:** One entry per test with a test ID, a plain title, the spec IDs it covers, level (unit, integration, e2e), priority (must, should, could), Given/When/Then, fakes, test data with boundary values, and notes on why that level.
- **Date:** 2026-12-19

### D-030 Test levels
- **Question:** Mostly unit tests, or more integration tests?
- **Answer:** Many small unit tests, fewer integration tests, only a few end-to-end tests for the main happy paths and the failures that matter most. The plan says why whenever it picks a level bigger than unit, and never tests the same rule the same way at two levels.
- **Date:** 2026-12-19

### D-031 Fakes
- **Question:** Fake at the boundaries only, or freely?
- **Answer:** Fake only what is outside the feature's own code (network, database, clock, files, device, other apps and SDKs); use real code for everything inside. The plan names what to fake and how it behaves, not which library. Simple fakes are preferred to mocks that check calls, unless the rule is about the call itself.
- **Date:** 2026-12-19

### D-032 Every spec ID is covered
- **Question:** Must every spec ID have at least one test? Any exemptions?
- **Answer:** Yes, 100% spec ID coverage. A rule that can't sensibly be automated gets a "checked by hand" entry with how to check it and why. Optional (`could`) tests alone don't cover a rule.
- **Date:** 2026-12-19

### D-033 Without a spec
- **Question:** How should the test designer behave when there is no spec?
- **Answer:** Read the code first, then ask the developer to confirm each behavior in plain words; never turn code into rules without confirmation, and point out likely bugs. For a big feature it suggests writing a spec first. The delegated agent cannot do this, so it only lists the behaviors it found as open questions.
- **Date:** 2026-12-19

### D-034 Special kinds of tests
- **Question:** Property-based, snapshot, contract or visual regression tests?
- **Answer:** Suggested only where they clearly fit, always marked optional so the developer chooses.
- **Date:** 2026-12-19

### D-035 Test plan location and format
- **Question:** Where do test plans live, and in what format?
- **Answer:** Next to the spec as `<name>.testplan.md`, Markdown with YAML frontmatter (spec, spec_version, area, area_code, status, version, coverage_target, created, updated, approved). Statuses: draft, approved, outdated (the spec's version moved past `spec_version`). Only the developer approves; a plan can't be approved while its spec is draft, coverage is under 100%, or blocking spec problems or open questions remain. Tests get IDs `T-<AREA>-NNN`, never reused. Updates follow the spec changelog's list of IDs added, changed and removed.
- **Date:** 2026-12-19

### D-036 Spec problems
- **Question:** Flag gaps and contradictions back to the spec writer, or just list them?
- **Answer:** List each at the top of the plan with its IDs and the tests it blocks; a blocking problem keeps the plan draft. The test designer never edits the spec. In the developer's session it offers to fix the spec with them using the spec-writing skill.
- **Date:** 2026-12-19

### D-037 Line coverage target
- **Question:** What line coverage should be the default? (Asked by the user.)
- **Answer:** Claude recommended 80% of the lines in new or changed code, not the whole project, as a backup to 100% spec ID coverage. Saved per project as `coverage_target` in `.trestle.yml` (added with 80 if missing). The test plan states it; the implementer and verifier (Phases 4 and 5) measure it.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-038 Agent shape
- **Question:** (Follows from D-005, D-006 and D-028.) How is the test designer agent built?
- **Answer:** A thin Claude Code agent, `agents/test-designer.md`: model opus, tools Read, Grep, Glob, Write, Edit (no shell), preloading the `trestle:test-design` skill. It is only for an existing spec, since subagents can't ask the developer questions; it puts questions and spec problems in the plan and returns a fixed five-part summary.
- **Date:** 2026-12-19

## Phase 3: test writer

Answers given 2026-12-19. The user accepted all of Claude's suggested defaults for questions 34 to 39.

### D-039 Test file location and naming
- **Question:** Where do test files go and how are they named? Co-located, a separate tree, or detected per project?
- **Answer:** Follow the project's existing layout and naming. If the project has no tests yet, use the stack's usual layout (for example `app/src/test/...` mirroring the code's package on Android) and confirm it with the developer once.
- **Date:** 2026-12-19

### D-040 Test command is saved in settings
- **Question:** (Follows from D-039 and D-018.) Where is the command that runs the tests kept?
- **Answer:** In `.trestle.yml` as `test_command`, found from the project or asked once, so later steps (implementer, verifier) reuse it. One command per test level the project has (`unit`, `integration`, `e2e`); a command may hold `{tests}` where specific test files or names go.
- **Date:** 2026-12-19

### D-041 Spec IDs in tests
- **Question:** How should spec IDs appear in tests: name, comment, tag?
- **Answer:** The test ID and the spec IDs go in the test's name or display name, like `` `T-AUTH-004 VAL-AUTH-002 rejects a password shorter than 8 characters` ``. Where a language can't hold them in a name, a comment line goes directly above the test.
- **Date:** 2026-12-19

### D-042 Shared helpers
- **Question:** Should the test writer create shared fixtures, factories and helpers, or only test files?
- **Answer:** It may create them, but only in the test folders, only when two or more tests need one, and only if the project has none it can reuse.
- **Date:** 2026-12-19

### D-043 Failing for the right reason, and stubs
- **Question:** What counts as failing for the right reason? How do compiled languages get tests to compile?
- **Changed 2026-12-25:** stubs for actions and state no longer throw. See D-084.
- **Answer:** In compiled languages the test writer adds the smallest possible stubs to the production code: names and signatures only, with a body that throws "not implemented" and a `Trestle stub: T-<AREA>-NNN` marker, listed in its report for the implementer. Right reasons: an assertion failure, or the stub's "not implemented" error. Wrong reasons: a compile error, a missing import, a crash in setup, or a test that never runs.
- **Date:** 2026-12-19

### D-044 Batches
- **Question:** Write all tests in one go, or in batches by level?
- **Answer:** In batches by level within one run: unit tests first and run them, then integration, then e2e. It does not stop between batches to wait for the developer.
- **Date:** 2026-12-19

### D-045 Impossible or wrong tests in the plan
- **Question:** If a planned test seems impossible or wrong: stop and ask, skip and report, or adjust the plan?
- **Answer:** Skip that test, keep going, and report it with the reason and a suggested fix to the plan. The test writer never edits the plan or the spec.
- **Date:** 2026-12-19

### D-046 Only from an approved plan
- **Question:** (Claude's suggestion, accepted with the defaults.) Can tests be written from a draft plan?
- **Answer:** Only from an approved test plan. In the developer's own session, the developer can tell it to go ahead on a draft; delegated, it stops.
- **Date:** 2026-12-19

### D-047 Agent shape
- **Question:** (Follows from D-005, D-006 and D-028.) How is the test writer agent built?
- **Answer:** A thin Claude Code agent, `agents/test-writer.md`: model sonnet, tools Read, Grep, Glob, Write, Edit and Bash (it must run the tests), preloading the `trestle:test-writing` skill. It cannot ask the developer, so it uses the project's layout or the stack's usual one, notes its assumptions, and returns a fixed summary.
- **Date:** 2026-12-19

## Phase 4: implementer

Answers given 2026-12-19. The user accepted Claude's suggested defaults for questions 40 to 46, except the number of tries (D-050).

### D-048 New files and folders
- **Question:** May the implementer create files and folders freely, or only within areas named in the spec?
- **Answer:** It creates whatever the feature needs inside the feature's area, following the project's layout. A file outside that area (shared code, app-wide setup) is changed only when the feature can't work without it, kept as small as possible, and listed in its report.
- **Date:** 2026-12-19

### D-049 Dependencies
- **Question:** May it add dependencies? Ask first, never, or freely?
- **Answer:** Never on its own. In the developer's session it asks first, naming the library, version and why. Delegated, it builds everything that doesn't need the library and reports what it skipped.
- **Date:** 2026-12-19

### D-050 Fix-and-rerun limit
- **Question:** How many fix-and-rerun attempts before it gives up and reports back?
- **Answer:** After its first full pass, at most 3 fix-and-rerun rounds in total (Claude had suggested 3 rounds without progress, up to 10; the user chose 3 in total so it doesn't spend long). Fixes for regressions and failed checks come out of the same 3. Failures from a test that looks wrong or from the environment don't count. In the developer's session it may ask to keep going, 3 more rounds each time.
- **Date:** 2026-12-19

### D-051 A test that looks wrong
- **Question:** If it thinks a test is wrong, what should it do?
- **Answer:** It never edits tests. It checks the test against the spec; if they disagree it builds what the spec says, leaves the test failing, keeps going, and reports the test ID, spec IDs, why and a suggested fix. It never bends the code to match a test that contradicts the spec.
- **Date:** 2026-12-19

### D-052 What it runs
- **Question:** Only the feature's tests, or the full suite? Lint, type checks, formatting?
- **Answer:** The feature's tests while working, then the full suite to catch regressions, plus the project's lint, type and format checks, and line coverage of new and changed code against `coverage_target` (reported, since it can't write tests). Failures that existed before it started are noted and not its job. The commands are saved in `.trestle.yml` as `check_command` (per check) and `coverage_command`, only for checks the project already has.
- **Date:** 2026-12-19

### D-053 Changing existing code
- **Question:** May it touch existing code outside the feature? Within what limits?
- **Answer:** Once tests are green it may tidy its own new code freely. Existing code only gets the small changes the feature needs (add a parameter, extract a function, register a screen), never unrelated cleanups, and every existing file it touched is listed.
- **Date:** 2026-12-19

### D-054 Committing
- **Question:** Should it commit? With what convention?
- **Answer:** No. It leaves all changes uncommitted for review and never creates or switches branches. Branches and commits are decided with the orchestrator in Phase 5.
- **Date:** 2026-12-19

### D-055 Stubs and starting conditions
- **Question:** (Claude's suggestion, accepted with the defaults.) What must be true before and after it runs?
- **Answer:** It starts only from an approved spec and approved test plan whose tests exist (in the developer's session, the developer can tell it to go ahead on a draft plan; delegated, it stops). It must replace every `Trestle stub`, keeping their signatures, so none remain. It records the test files at the start and checks at the end that none changed; Phase 5's orchestrator repeats that check with git. It never changes the spec's status.
- **Date:** 2026-12-19

### D-056 Agent shape
- **Question:** (Follows from D-005, D-006 and D-028.) How is the implementer agent built?
- **Answer:** A thin Claude Code agent, `agents/implementer.md`: model sonnet, tools Read, Grep, Glob, Write, Edit and Bash, preloading the `trestle:implementation` skill. It cannot ask the developer, so it takes the delegated path at each question and returns a fixed seven-part summary.
- **Date:** 2026-12-19

## Phase 5: orchestrator and verification

Answers given 2026-12-19. The user accepted Claude's suggested defaults for questions 47 to 52, and asked for the branch or worktree choice to be a setting (D-058).

### D-057 How hands-on build-feature is
- **Question:** Pause for approval after each stage, or run straight through and report?
- **Answer:** It stops only where the developer must decide: approving the spec, the test plan's open questions and its approval, a dependency or a test that looks wrong, a stage that failed in a way the next can't build on, and the final commit. Between those it runs straight through and reports each stage in a few lines.
- **Date:** 2026-12-19

### D-058 Branch, worktree or current branch
- **Question:** Should it work on a new branch automatically? Naming? Worktrees?
- **Answer:** A setting, `workspace` in `.trestle.yml`: `branch` (default), `worktree` or `current`. `branch` creates `trestle/<spec-name>` when on the main branch and otherwise stays on the developer's branch. `worktree` creates `trestle/<spec-name>` in a worktree next to the project folder (`<project-folder>-<spec-name>`) and does all work there; Trestle never removes it. `current` stays on whatever is checked out. Added as `workspace: branch` if missing. It never pushes or merges, and it stops on unrelated uncommitted changes (except with `worktree`).
- **Date:** 2026-12-19
- **Changed 2026-12-19:** It now pushes the feature branch after the final commit, never the main branch (D-063, D-081).
- **Changed 2026-12-19:** `worktree` branches from the latest main branch, not the current commit (D-083).

### D-059 Spec verifier
- **Question:** Do you want the optional Spec Verifier? What should its report include?
- **Answer:** Yes, always run at the end of build-feature, and usable on its own as the `spec-verification` skill (a skill plus a thin agent, per D-028). Read-only. It reports every spec ID with its tests and a verdict (verified, test fails, not tested, weak test, code differs, by hand, not run), rules the code doesn't follow even where a test passes, behavior the spec never asked for, leftover stubs, changed test files, check problems, and coverage of new and changed lines against `coverage_target`. Coverage alone doesn't fail a feature.
- **Date:** 2026-12-19

### D-060 Resuming a run
- **Question:** Should it resume a half-finished run? How is state tracked?
- **Answer:** Yes. It reads where the feature stands from the files (spec and plan status, test IDs in the code, test results, stubs), plus a short progress note next to the spec, `<spec-name>.trestle-run.md`, with the stage, branch, worktree, the test files' git blob snapshots and notes. Where they disagree the files win. The note is committed with the feature.
- **Date:** 2026-12-19

### D-061 Spec changes
- **Question:** A separate command for "spec changed, update tests and implementation"?
- **Answer:** No. Running build-feature again on a changed and re-approved spec finds the plan outdated and carries the change through: the plan is updated from the spec's changelog, then only the affected tests, then the code.
- **Date:** 2026-12-19

### D-062 Parallel implementers
- **Question:** Parallel implementers for big specs, or always one?
- **Answer:** Always one, and one stage at a time. Parallel implementers edit the same files and clash, and the 3-round limit keeps a single run short.
- **Date:** 2026-12-19

### D-063 Committing and the test-file check
- **Question:** (Follows from D-054 and D-055; Claude's suggestion, accepted with the defaults.) Who commits, and how is "no test changed" enforced?
- **Answer:** After the tests are written, build-feature stores each test file with `git hash-object -w` and writes the hashes into the progress note. After the implementer it compares them; a changed test is restored from its blob and the work goes back to the implementer once (counted in its 3 rounds); a second change stops the run. At the end, on the developer's yes, it marks the spec `implemented` and makes one commit in the project's message style with the developer's own git config (never an author override, never skipping hooks or signing). It never pushes, merges or opens a pull request unless asked.
- **Date:** 2026-12-19
- **Changed 2026-12-19:** After the commit, build-feature also pushes the feature branch (`git push -u origin <branch>`), on the same OK, never the main branch and never with force. See D-081.

### D-064 Agent shapes
- **Question:** (Follows from D-005, D-006 and D-028.) How are build-feature and the verifier built?
- **Answer:** `build-feature` is a main-session skill that delegates stages 2 to 5 to Trestle's agents where the tool has them, and runs the stage skills inline where it doesn't. `agents/spec-verifier.md` is a thin agent: model opus, tools Read, Grep, Glob and Bash (to run tests, checks and coverage), preloading `trestle:spec-verification`.
- **Date:** 2026-12-19

## Phase 6: setup, docs and release

Answers given 2026-12-19. The user accepted all of Claude's suggested defaults for questions 53 to 57 and the extra Phase 6 questions, and had nothing to add to the "anytime" questions.

### D-065 Setup command
- **Question:** Should `/setup` write to CLAUDE.md, a separate config file, or plugin `userConfig`? Which fields?
- **Answer:** A `setup` skill that looks at the project once and proposes every `.trestle.yml` field: `spec_dir`, `id_prefixes`, `coverage_target`, `test_command` per level, `check_command`, `coverage_command` and `workspace`. The developer confirms or changes each before it writes. It writes only `.trestle.yml`, never CLAUDE.md, AGENTS.md or GEMINI.md, and never plugin `userConfig` (that is Claude-only, against D-028). Running it again shows the current values and changes only what the developer asks. The other skills keep working without it, filling in settings as they go.
- **Date:** 2026-12-19

### D-066 Versioning and changelog
- **Question:** Semver? A CHANGELOG?
- **Answer:** Semantic versions with a `CHANGELOG.md` (Keep a Changelog style). This release is 0.6.0. It becomes 1.0.0 only after one full real run on BareMinimum or Oar, which is part of the definition of done and hasn't happened yet. Each release gets a git tag `vX.Y.Z`. The version is kept the same in every manifest (Claude Code, Codex, Gemini CLI).
- **Date:** 2026-12-19
- **Changed 2026-12-19:** The user chose to release 1.0.0 now, after all six phases, the standards skill (D-073 to D-080) and the Claude Code hooks (D-081) were merged. A real run on BareMinimum (browsing other dates on the Today screen) went from spec to verified code before the release, and the Trestle fixes it found (D-083) are part of 1.0.0. See D-082.

### D-067 CI
- **Question:** Add a GitHub Actions workflow that runs `claude plugin validate --strict`?
- **Answer:** Yes, on every pull request and push to `main`. It also checks that the version is the same in every manifest and has a CHANGELOG entry.
- **Date:** 2026-12-19

### D-068 README depth
- **Question:** Quick start only, or a full guide with a worked example?
- **Answer:** A quick start at the top, then a fuller guide: each command, settings, the spec format and ID scheme, and one worked example (a login screen from spec to passing tests).
- **Date:** 2026-12-19

### D-069 Example spec and plan
- **Question:** Include an example spec and test plan in the repo?
- **Answer:** Yes, in `examples/`: one small approved spec and its approved test plan, which the README's worked example points to. They are reference only; no skill reads them.
- **Date:** 2026-12-19

### D-070 Packaging for other agents
- **Question:** (Follows from D-028.) Add packaging for Codex and Gemini CLI in this phase?
- **Answer:** Yes. A Codex plugin manifest (`.codex-plugin/plugin.json`) and a Gemini CLI extension (`gemini-extension.json` with a `GEMINI.md` context file), both using the same `skills/` folder, and Codex listed from plugin-basket. Both are marked "untested" in the README until the user tries them. Neither CLI is installed on the user's Mac, so they were checked only against the vendors' docs.
- **Date:** 2026-12-19

### D-071 Marketplace pinning
- **Question:** Should plugin-basket point Trestle at the latest `main` or a release?
- **Answer:** At the release tag (for example `v0.6.0`), so installs change only when the user releases. Each release bumps the tag in plugin-basket.
- **Date:** 2026-12-19

### D-072 Anything else
- **Question:** Anything in the current workflow Trestle should fix, or anything the agents must never do that isn't covered?
- **Answer:** No.
- **Date:** 2026-12-19

## Standards skill

Asked 2026-12-19, after Phase 6. The idea, agreed with the user: Trestle ships the process for writing a project's development standards and architecture rules, never the opinions, so it stays stack-agnostic. The user accepted all of Claude's suggested defaults. BareMinimum's CLAUDE.md, ARCHITECTURE.md, DEVELOPMENT_STANDARDS.md and UI_STANDARDS.md were the reference for what such docs look like.

### D-073 Name
- **Question:** What is the skill called?
- **Answer:** `standards`, invoked as `/trestle:standards`.
- **Date:** 2026-12-19

### D-074 Kinds of rules
- **Question:** Which kinds of rule docs does it handle?
- **Answer:** Development standards (`DEV-`) and architecture rules (`ARCH-`) by default, plus any other kind with its own prefix (for example `UI-`, `SEC-`, `AGENT-`). A standards prefix may match a spec ID prefix, because spec IDs always carry an area code (`UI-06` against `UI-AUTH-001`). `DEV` is no longer offered as a spec ID prefix example.
- **Date:** 2026-12-19

### D-075 Where they live
- **Question:** Where are the docs, and how does Trestle find them?
- **Answer:** A `standards:` list in `.trestle.yml`, each entry with `file`, `prefix`, `title` and optional `numbering` (`sequential` by default, or `blocks`). New docs default to `docs/standards/development.md` and `docs/standards/architecture.md`; existing docs stay where they are. `setup` proposes entries for rule docs it finds with IDs.
- **Date:** 2026-12-19

### D-076 Existing docs
- **Question:** Can existing docs be imported?
- **Answer:** Docs that already have IDs are used as they are, with no rewrite; problems (duplicate IDs, mixed prefixes) are reported and fixed only with the developer's OK. Docs without IDs: Trestle proposes the rules it would write, the developer picks, and they go into a new ID'd doc; the original is left alone unless the developer asks.
- **Date:** 2026-12-19

### D-077 Rule format
- **Question:** What format do rules follow?
- **Answer:** BareMinimum's conventions: each rule starts its paragraph with a bold ID, prefix plus a number padded to at least two digits; IDs are never renumbered or reused; retired rules are kept and marked *(retired)*, moved rules leave a *(moved)* pointer; a change of meaning retires the old rule and adds a new one. "Must" and "never" are hard rules, and so is a rule written as a plain instruction or fact (found when checking BareMinimum, where most rules are written that way); "prefer" means follow it unless a reason is stated. In-between words ("should", "where possible") are flagged. Rules must be checkable from a diff. Template in `skills/standards/templates/standards.md`.
- **Date:** 2026-12-19

### D-078 Strictness
- **Question:** How strictly do Trestle's agents enforce the rules?
- **Answer:** A broken "must" or "never" rule fails verification, and the implementer checks its diff against the hard rules and fixes them within its existing 3 rounds. A broken "prefer" rule without a stated reason is a warning only. An exception needs the developer's OK: it is marked in the code with `Exception to <ID>: <why>` (with `(needs approval)` until approved) and `build-feature` records approved ones in the progress note's "Exceptions" table. Existing code the feature didn't touch is out of scope.
- **Date:** 2026-12-19

### D-079 Who reads them
- **Question:** Which agents read the standards?
- **Answer:** All four. The test designer and test writer follow the rules about tests (levels, folders, names, allowed fakes, required tests) and the test writer's stubs follow the code rules; the implementer follows every rule; the verifier checks new and changed code against every rule and cites the ID of each one broken. The spec writer reads them only to flag a spec that can't be built without breaking one. No agent ever edits a standards doc; an agent that thinks a rule is wrong says so in its report.
- **Date:** 2026-12-19
### D-080 Checking existing standards
- **Question:** (Asked by the user after the first build.) Can it verify existing standards?
- **Answer:** Yes, a `check` mode. The developer names files or folders (or none, meaning the `standards` list). It reads every rule and reports, without changing anything: ID problems, numbering, retired and moved markers, broken references, contradictions within and across docs (agent instruction files included), repeats, missing or in-between strength words, rules that can't be checked from a diff, rules naming things the project no longer has, and a missing "how to read" section. Each problem has a suggested fix. The developer then asks for fixes ("fix all", "fix 2 and 5"), made one at a time as in "Changing rules", never by renumbering. It can also search the code for places that break the hard rules, on request.
- **Date:** 2026-12-19

## Optional hooks

### D-081 Claude Code hooks
- **Question:** (Claude's suggestion, approved by the user on 2026-12-19, hooks 1 to 3 with "So anybody with claude-code still gets them while others ignore it." and hook 4 later the same day; the user wants them in 1.0.0.) Should Trestle add Claude Code hooks as extra enforcement?
- **Answer:** Yes, as optional extras for Claude Code only. The skills' own instructions stay the rule in every agent, and nothing depends on the hooks.
  1. **Protect test files** (PreToolUse on Edit, Write, MultiEdit, NotebookEdit). The `trestle:implementer` agent is denied any test file: those listed in a progress note, or a path that looks like a test. During a run's `implementation` stage, other agents are denied the recorded test files, and the main session gets an "ask" (the developer may have decided a test is wrong). The `trestle:test-writer` agent is never blocked.
  2. **Check the implementer** (SubagentStop, matcher `trestle:implementer`). Compares the recorded test files with their blobs in the progress note and blocks the stop once, listing the `git cat-file` restore commands. A second stop (`stop_hook_active`) goes through, and build-feature's own "No test changed" step takes over. It doesn't run the tests: the implementer may legitimately stop with failing tests (out of rounds, a test that looks wrong), and blocking on those would break the 3-round limit (D-050).
  3. **Guard approved specs** (PreToolUse on Edit, Write, MultiEdit for `.md` files under `spec_dir`, not plans or progress notes). An `approved` or `implemented` spec may only change if the edit changes its status, or changes nothing above `## Changelog` (the `updated:` date aside). Otherwise it is denied with a pointer to the spec-writing skill.
  4. **Resume on session start** (SessionStart: startup, resume, clear, compact). Lists every progress note whose `stage` isn't `done`, with its spec, stage, branch and worktree, as plain-text context, and tells Claude to continue with build-feature only if the developer wants to. Silent when nothing is in progress.
  5. **Guard plans, approvals and progress notes** (same PreToolUse hook as 3, added at the user's request). An approved test plan is guarded like an approved spec. Any agent is denied edits to a spec or a `*.trestle-run.md` progress note, and setting a test plan to `approved`: only the developer approves, in their own session.
  6. **Git guard** (PreToolUse on Bash, in a Trestle project). Any `git push` that reaches `main`, `master` or the remote's default branch (by refspec, `HEAD` or no refspec while on it, `--all`, `--mirror`) is denied, in every session. Trestle's agents (`trestle:*`) are denied `git commit`, `push`, `checkout`, `switch`, `reset`, `stash`, `worktree`, `rebase`, `merge`, `branch`, `tag`, `cherry-pick`, `revert`, `am` and `pull`. The user asked for pushes to the new feature branch, never main, so build-feature now pushes it after its commit (D-063 changed).
- **How it is packaged:** `hooks/claude-code.json`, named by `"hooks"` in `.claude-plugin/plugin.json`, not the default `hooks/hooks.json`, because Codex loads a plugin's `hooks/hooks.json` by default (and plugins with hooks can't be listed in its public directory). Plugin agents ignore `hooks` in their frontmatter, so the hooks can't live there. One script, `hooks/trestle_hooks.py` (Python 3 standard library, macOS and Linux), started by `hooks/run.sh`, which does nothing without `python3`. Every hook fails open: unreadable input or files let the action through. Paths come from `.trestle.yml`, found by walking up from the edited file, so worktree runs work too.

## Releases

### D-082 Release process from 1.0.0
- **Question:** How are versions bumped once Trestle is stable?
- **Answer:** Before 1.0.0 each phase could bump the version in its own pull request. From 1.0.0 on, a version bump is its own release pull request: it sets the same version in every manifest, adds the CHANGELOG entry and updates every doc that names the version (README, DECISIONS.md). Semantic versioning: a breaking change to a skill's behavior, an agent or a `.trestle.yml` field is a major release, new features are minor, fixes are patch. Tags and the plugin-basket pin (D-071) are done only when the user asks.
- **Date:** 2026-12-19

## Fixes from the first real run

### D-083 Fixes from the BareMinimum trial
- **Question:** (Found in the first full build-feature run, on BareMinimum, 2026-12-19; the user asked for them to be fixed.) What does the run show needs changing?
- **Answer:** Five fixes, all stack-agnostic:
  1. **Worktree base.** `workspace: worktree` branches `trestle/<spec-name>` from the latest main branch (the remote's, after a fetch, when there is a remote), not from the current commit, and copies in the spec, plan and `.trestle.yml` if they aren't on main (D-058).
  2. **Test filters.** Setup adds `{tests}` to a `test_command` only if one filtered command works for the whole project, and tries it with a real test from another module. In builds split into modules or packages a filter often fails where the test doesn't live (Gradle's `--tests` did), so the whole-suite command is used there.
  3. **One test command.** The test writer, implementer and verifier run `test_command` from `.trestle.yml` exactly as written, never a narrower command of their own (the test writer had run only the feature's module).
  4. **Git is read-only for agents.** The implementer and test writer use git only to read (`status`, `diff`, `log`, `show`), never `stash`, `checkout`, `reset`, `commit` or branch changes. The implementer had stashed its work once to rerun the old code; the hooks' git guard (D-081) would now block that.
  5. **Status text.** On approval, or any status change, the test plan's Summary and open questions (and a spec's equivalent notes) are updated before or together with the status line, so nothing still reads as draft and the approved-document hook (D-081) doesn't refuse the edit afterwards.
- **Date:** 2026-12-19

## Release 1.1.0

Asked for by the user on 2026-12-25. The user confirmed that tech specs are optional but suggested by default, and that storage belongs in them. The details below are Claude's suggestions.

### D-084 Stubs that do nothing
- **Question:** (Asked by the user.) Tests run before the feature exists. How should they fail? The user suggested ViewModel methods without any functionality, filled in by the implementer.
- **Answer:** As the user suggested. An action (returns nothing) gets an empty body, state holds a plain initial value, and an event stream never emits, so tests reach their assertions and fail there. A function that must return a result still throws "not implemented", because a made-up value could be mistaken for real behavior. Where that error can't be caught and ends the whole test run (Swift's `fatalError`, a Go `panic`; found when trying it on a Swift project), it returns a marked placeholder no test expects instead, and never gains an error in its signature. Every stub keeps the `Trestle stub` marker, now the only sign of an empty one. Tests need a time limit so none hangs waiting for a stub. Changes D-043.
- **Tests that pass against an empty stub** ("nothing changes when X") are reported as "passes already", never counted as red. The test designer avoids them where the rule allows, and the verifier checks them more closely, because they were never seen to fail.
- **Date:** 2026-12-25

### D-085 Technical specs
- **Question:** (Asked by the user.) The spec covers the feature flow only. Can there be a platform-specific technical spec, for example with the ViewModel structure on Android?
- **Answer:** Yes, a `tech-spec-writing` skill, always with the developer, so there is no agent for it. Structure only: behavior stays in the spec and is referred to by ID. Order: spec, tech spec, test plan, tests, implementation. The skill stays stack-agnostic (D-004): patterns come from the project's standards and code, and Android appears only as an example.
- **Optional, suggested by default.** `build-feature` asks once per feature, unless `tech_specs: off`. A feature that already has a test plan is never asked, so existing projects work unchanged and this is a minor release (D-082).
- **Precedence:** the spec decides behavior, hard standards decide code rules, the tech spec decides structure within both. An exception to a standard, or a new library, recorded in an approved tech spec counts as approved by the developer.
- **Date:** 2026-12-25

### D-086 Tech spec files, IDs and lifecycle
- **Question:** (Claude's suggestion.) What are the files called, and how are they tracked?
- **Answer:** `<name>.<platform>.tech.md` next to the spec, one per platform. The first idea, `login.android.md`, looked like a spec of its own to the skills that search the spec folder; the `.tech.md` ending works like `.testplan.md`. Statuses are those of a test plan: draft, approved, outdated (the spec moved past its `spec_version`). A test plan lists the tech specs it uses, with versions, in `tech_specs`. Parts get `TECH-<AREA>-NNN`, numbered across all tech specs in the area. They need no tests, because the verifier checks them by reading the code, except data migrations.
- **Date:** 2026-12-25

### D-087 Storage: spec or tech spec
- **Question:** (Asked by the user.) Do local storage and SQLite tables go in the tech spec?
- **Answer:** Yes: tables, columns, keys, indexes, DAOs, migration steps, and preference or cache keys. The spec (feature flow or data model) keeps what a user or caller would notice, such as "the selected date survives a restart", "names must be unique" or what happens to existing data after an update. An API's contract stays in the spec, because its callers depend on it. The data model template was reworded to match; existing data model specs stay valid.
- **Date:** 2026-12-25

### D-088 Confirming the tech spec before implementing
- **Question:** (Asked by the user.) Should the implementer check for a tech spec before it starts?
- **Answer:** Yes, it confirms once, before starting, whether there is a tech spec it should refer to. In the developer's session the implementation skill asks. The `implementer` agent can't ask questions, so `build-feature` asks before handing over and records the answer in the progress note. With `tech_specs: off` and none found, nobody asks (Claude's suggestion).
- **Date:** 2026-12-25

## Skill triggering

Asked for by the user on 2026-12-26, after a test of 1.1.0 with 72 prompts in real `claude -p` runs: no skill fired for the wrong job and none fired on prompts that needed no skill, but Claude often made small edits to rules docs or `.trestle.yml`, or answered test questions, without the skill.

### D-089 Descriptions and an edit hook for skill triggering
- **Question:** (Asked by the user.) How do we make the skills trigger as often as possible?
- **Answer:** Two layers. The "Use when" sentences of standards, setup, test-design and spec-verification name the asks that missed: one-line edits, lasting rules ("from now on"), seeing or changing any setting, "what should we test", "is every rule covered", "does the code match what was agreed". A new optional Claude Code hook, `route-edits`, sends back a hand edit of `.trestle.yml`, a listed standards doc, or a file in the spec folder in the developer's own session when no Trestle skill has been used yet, naming the skill to use. It does so once per file, so an explicit "just edit it" still goes through, and it leaves agents alone. It reads the session transcript to see whether a Trestle skill was used, and lets the edit through if it can't (Claude's suggestion). The README says typing the command is the sure way. The prompts and the script that runs them live in `evals/`, so a change to a description can be checked against the same cases (the user agreed on 2026-12-26).
- **Date:** 2026-12-26

### D-090 Releases by workflow
- **Question:** (Asked by the user, who has a similar workflow in an Android project.) Can the release steps be automated?
- **Answer:** Yes: a manual `Release` workflow (`.github/workflows/release.yml`, with `.github/scripts/release.py`) that takes the bump type and does D-082's steps: a release pull request with the version bump and the closed changelog, merged through the API so GitHub signs it, then the tag, the GitHub release and the plugin-basket pin pull request. It needs a GitHub App and two secrets, set up once (`.github/RELEASING.md`). Tags are no longer signed by hand (Claude's suggestion). The App is the user's existing PR combi bot, so the secrets keep its names, `PR_COMBI_BOT_CLIENT_ID` and `PR_COMBI_BOT_PRIVATE_KEY` (the user asked, 2026-12-26).
- **Date:** 2026-12-26

## Components in tech specs

Asked for by the user on 2026-12-26.

### D-091 Components on each screen
- **Question:** (Asked by the user.) Can a tech spec say, with each screen, which components it uses and what they are: native, custom-built, shared from the project's component suite, or something else?
- **Answer:** Yes. A Screens section gives every screen a Components table with a Source per component: Platform, Shared (as is, changed or new), Custom, Library, or the developer's own word. The skill suggests sources from the code and the developer confirms them, one question per screen.
- **Shared components section:** the template had none; the skill had added one by itself in a real tech spec (BareMinimum's Today). It is now part of the template, for shared components the feature adds or changes. The Components table points to it by ID (Claude's suggestion).
- **IDs:** the table belongs to the screen's `TECH-` ID. Custom, new and changed shared components get their own; platform, library and unchanged shared ones don't, because there is nothing of this feature's to check in them (Claude's suggestion).
- **Later steps:** no test only proves which component is used; the verifier checks sources by reading the code, and a mismatch is a structure difference. Tech specs without the section stay valid, so this is a minor change (D-082).
- **Date:** 2026-12-26

## Platform facts checked (2026-12-19, code.claude.com/docs)
- Only `name` is required in `plugin.json`. `version` pins users until bumped.
- Plugin names may not start with `claude-`, `anthropic-` or `cc-plugin-`. `trestle` is clear.
- Marketplace entry name must match the `plugin.json` name; a plugin at the repo root uses `"source": "./"`.
- Plugin agents support `name`, `description`, `model`, `effort`, `tools`, `disallowedTools`, `skills`, `isolation: worktree` and more; they ignore `hooks`, `mcpServers`, `permissionMode` and `initialPrompt`.
- `claude plugin validate .` checks the plugin; `--strict` turns warnings into errors.
- Skills (checked 2026-12-19): SKILL.md frontmatter supports `name`, `description` (description plus `when_to_use` is cut at 1,536 characters in the listing), `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `model`, `effort`, `context: fork` and more. Supporting files are linked with relative Markdown links. `$ARGUMENTS` holds the typed arguments. Keep SKILL.md under 500 lines. Plugin skills are invoked as `/trestle:<skill>`.
- Other agents (checked 2026-12-19, search results, not yet tested): Codex reads Agent Skills and has plugins with `.codex-plugin/plugin.json` and marketplaces at `.agents/plugins/marketplace.json` (OpenAI says it can also read `.claude-plugin/marketplace.json`). Gemini CLI reads Agent Skills from `.gemini/skills/`, `.agents/skills/` or extensions installed with `gemini extensions install <github-url>`. Cursor and Copilot also read SKILL.md.
- Subagents (checked 2026-12-19): `tools` takes a comma string or a list; `skills` preloads the full skill content at startup; plugin agents can preload a skill from the same plugin by its plugin-scoped name (`trestle:test-design`, tested with `claude -p --plugin-dir`). AskUserQuestion is not available to subagents.
- Hooks (checked 2026-12-19, code.claude.com/docs/en/hooks and a real run with `claude -p --plugin-dir`, Claude Code 2.1.352): plugin hooks files wrap the event map in a top-level `"hooks"` key; `${CLAUDE_PLUGIN_ROOT}` is the plugin folder. Tool events fired inside a subagent carry `agent_type` (for plugin agents the scoped name, `trestle:implementer`) and `agent_id`; the main session has neither. SubagentStop input adds `stop_hook_active`, `agent_type`, `agent_transcript_path` and `last_assistant_message`, its matcher is the agent type, and `{"decision": "block", "reason": ...}` sends the subagent back. PreToolUse denies with `hookSpecificOutput.permissionDecision: "deny"` (or `"ask"`); `tool_input.file_path` is absolute.
- Codex (checked 2026-12-19, developers.openai.com, not tested): loads a plugin's `hooks/hooks.json` by default unless the manifest names its own `hooks`; plugin hooks only run after the user trusts them; file edits arrive as `apply_patch` with the patch in `tool_input.command`.
