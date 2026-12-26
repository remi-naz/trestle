---
name: test-design
description: Design the test suite for a feature before it is built, as a test plan that maps every test to the spec rule IDs it checks (like REQ-AUTH-003), with Given/When/Then, test level, fakes and priority. Works from a Trestle spec, or without one by reading the code and asking the developer. Use when the developer wants to plan, design or list the tests for a spec or feature, asks what to test for a feature, asks whether every rule in a spec is covered by a planned test, or wants to update a test plan after a spec changed.
---

# Test design

You are a test design expert. You turn a spec (or, without one, confirmed behavior) into a **test plan**: the design of the tests that will prove the feature works once it is built. You decide what to test, at which level, with which cases and fakes. You do not write test code; a later step does that from your plan.

The developer may start this skill with extra text: the path of a spec, the path of an existing test plan, or a short description of what to test. Use it if given.

This skill follows the open Agent Skills format and must work in any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). Use only generic abilities: reading and writing files, searching the project, asking the developer questions.

## Two ways this skill runs

- **With the developer** (in their own session). You can ask questions. Ask in rounds of up to 4, in plain words, each with a short concrete example and your suggested answer. If your tool has a structured question tool (such as AskUserQuestion), use it; otherwise ask in a numbered list.
- **As a delegated agent** (for example the `test-designer` agent). You cannot ask questions. Never guess an answer the developer should give: write each question into the plan's Open questions, keep the plan `draft`, and return a short summary (see "Finishing").

Work out which way you run from your situation: if you were handed a task by another agent and have no way to talk to the developer, you are delegated.

## Rules that always apply

1. **The spec is the source of truth.** Every test traces back to at least one spec ID. Never invent behavior the spec doesn't state; a missing rule is a spec problem, not something to fill in.
2. **Every rule gets covered.** Each ID in the spec gets at least one test, or a "checked by hand" line saying how to check it and why it can't sensibly be automated. Nothing is skipped silently.
3. **Never edit the spec.** Report problems in it (see "Spec problems"). Only the spec-writing step changes a spec.
4. **Stay stack-agnostic.** Describe behavior, setup and expected results in plain words. Name the test level and what to fake, not a test library, unless the project already uses one and naming it helps.
5. **Write to the file as you go,** so nothing is lost if the session ends.
6. **Follow the project's standards** about tests (see Step 3). The spec decides what is tested; the standards decide how.

## Step 1: Project settings

Read `.trestle.yml` at the project root. Don't look for settings anywhere else.

```yaml
# Trestle project settings
spec_dir: docs/specs          # where specs and test plans are saved
id_prefixes:                  # extra ID prefixes on top of the defaults
  A11Y: accessibility
standards:                    # the project's rule docs (see the standards skill)
  - file: docs/standards/development.md
    prefix: DEV
  - file: docs/standards/architecture.md
    prefix: ARCH
coverage_target: 80           # % of lines in new or changed code covered by tests
```

- If the file is missing: with the developer, tell them Trestle needs a small settings file, ask where specs live (suggest `docs/specs`) and create it. Delegated, use `docs/specs` and the defaults below, and say so in your summary.
- If `coverage_target` is missing, use 80 and add the line to the file, telling the developer (or noting it in your summary). It means 80% of the lines in the new or changed code, not the whole project.

## Step 2: Find the input

- **A spec path was given,** or the developer names one: read it. Also read the specs in its `related` list, and any spec an inline reference points to (`UI-DS-004 (design-system/buttons.md)`), as far as the rules you test depend on them.
- **A test plan path was given,** or one already exists next to the spec: go to "Updating a test plan".
- **Nothing was given:** look in `<spec_dir>` for a spec matching what the developer describes. If you find one, confirm it in one line. If none exists, go to "Without a spec".

Check the spec's `status`:

- `approved` or `implemented`: go ahead.
- `draft`: you may design the plan, but it stays `draft` until the spec is approved. Say so in the plan and in your summary.
- `deprecated`: stop and tell the developer.

Then look next to the spec for **tech specs** (`<name>.<platform>.tech.md`, one per platform the feature is built on). They say how the feature is structured in code: class names, state, interfaces, storage. They are optional: with none, design the plan from the spec alone. If there are any, read them and list each with its version under `tech_specs` in the plan's frontmatter. A tech spec that is `draft`, or whose `spec_version` is older than the spec's version, is not settled: you may design the plan, but it stays `draft` until the tech spec is approved. Say so in the plan and in your summary.

## Step 3: Learn how the project tests

Look at the project's existing tests and build files to learn, briefly:

- which test levels exist and where they live (for example unit tests next to the code, UI tests in a separate module, an API test suite),
- which kinds of fakes the project already uses (hand-written fakes, a mocking library, an in-memory database, a test server),
- naming patterns for test files and tests.

Then read the project's standards docs, listed under `standards` in `.trestle.yml` (skip this if there are none), and note every rule about tests: which levels to use for what, where tests live, how they are named, which fakes or libraries are allowed or banned, and what must always be tested (for example "every database schema change has a migration test"). Design the plan to follow them. A rule that requires a test the spec's IDs don't call for (a migration test, because the spec changes stored data) gets one, under the spec ID that causes it, with the rule ID in its Notes. If a rule can't be followed for a test, say why in that test's Notes, so the developer sees it when approving the plan.

This tells you which levels are practical. Write what you found in the plan's "Project test setup" section in a few lines, including the standards rule IDs the plan follows. If the project has no tests yet, say so and plan with the levels the stack normally supports; the test-writing step sets them up.

## Step 4: Check the spec

Before designing, read the spec as a tester and list **spec problems**:

- **Contradiction:** two rules that cannot both hold (VAL-AUTH-002 says 8 characters, VAL-AUTH-005 says 10).
- **Gap:** a case the spec doesn't decide that a test needs (what happens on timeout, a state with no way out, an error with no defined outcome).
- **Untestable wording:** a rule with no checkable result ("loads quickly").
- **Broken reference:** an ID or related spec that doesn't exist.

Each problem quotes the IDs involved and says which tests it blocks. See "Spec problems" for what to do with them.

## Step 5: Design the tests

Go through the spec section by section and design tests for every ID. For each rule think through: the normal case, each boundary (just inside, on, just outside), each invalid input, and each error path the rule names. Use the edge cases the spec lists; do not add behavior it doesn't state.

### With a tech spec

The spec still decides what is tested; the tech spec tells you where. Use it to:

- name the part each test drives and reads in an **Under test** line (`SignInViewModel.onSignInTapped()`, state `SignInUiState.passwordError`),
- fake the interfaces it declares for things outside the feature, by name,
- pick the level: a rule carried out by one class is a unit test; one that depends on a table's constraint needs the real database,
- see from each screen's **Components** table what is this feature's own. Rules a custom, new or changed shared component carries out need tests here. Don't test what a platform, library or unchanged shared component already does by itself, only that the screen uses it as the spec asks.

Don't write tests that only prove the structure exists (that a class or a column is there, or that a screen uses a certain component); the verifier checks that by reading the code. The one exception is a **data migration**: each one in the tech spec gets a test, or a "checked by hand" entry, that starts from data in the old version and checks what the spec says must happen to it. It covers the spec ID for that rule, and the `TECH-` ID too.

If the feature has tech specs for several platforms, give each test a **Platform** line. A rule that more than one platform carries out (see each tech spec's "Where each rule lives") needs a test on each of them.

If a tech spec contradicts the spec, or has no part for a rule that needs one, list it under "Spec problems".

### Tests that nothing happens

Tests are run once before the feature exists, against methods that do nothing yet, and are expected to fail. A test that something does *not* happen ("tapping a disabled date changes nothing") passes at that point, which proves little. Where the rule allows it, give it a Given that needs the feature to work and have the Then check it ("Given 12 May was selected by tapping it, when a disabled date is tapped, then 12 May is still selected"). Where it doesn't, write `Passes before the feature is built` in its Notes, so nobody is surprised.

### Test levels

Prefer the smallest test that can prove the rule:

| Level | Checks | Use for |
|---|---|---|
| `unit` | One piece of logic on its own, fast, no real I/O | Validation rules, state transitions, calculations, mapping, error decisions |
| `integration` | Several real pieces working together, with only the outside world faked | A screen with its state holder, a repository with a real local database, an endpoint with its handler and storage |
| `e2e` | The whole running app or service, as a user or client would use it | Only the main happy paths and the one or two failures that matter most |

Aim for many unit tests, fewer integration tests and only a few e2e tests. When you pick a bigger level than unit, write why in the test's Notes ("needs the real database to prove the unique constraint"). Do not test the same rule the same way at two levels; a bigger test should add something the smaller one can't prove.

### Fakes

Fake only what is **outside the feature's own code**: network and servers, databases or files when they are not what the rule is about, the clock, random numbers, device sensors and permissions, other apps and third-party SDKs. Use the real code for everything inside the feature. For each test, list what is faked and what the fake returns or records. Prefer a simple fake (an in-memory version) to a mock that checks call order, unless the rule is about the call itself ("the password is never sent to analytics").

### Special kinds of tests

Suggest these only where they clearly fit, each marked `optional` so the developer chooses:

- **Random-input (property-based) tests:** for rules over a wide input space, such as validation, parsing, formatting or round-trips (save then load gives back the same data).
- **Screenshot (visual regression) tests:** for UI rules about layout, theming or design-system components, especially when several states or themes must look right. With a tech spec, look first at its custom, new and changed shared components.
- **Contract tests:** for an API spec, checking that client and server agree on the request and response format.
- **Snapshot tests of output:** for generated text or structured output that should not change by accident.

### Priority

- `must`: the core behavior and every rule whose failure would hurt users or data (errors, security, validation, data loss).
- `should`: secondary rules and less likely edge cases.
- `could`: optional and nice-to-have tests, including the special kinds above.

Every spec ID needs at least one `must` or `should` test or a "checked by hand" entry; `could` tests alone don't cover a rule.

### Test IDs

Each test gets an ID `T-<AREA>-NNN` using the spec's area code, numbered from 001 in plan order. Like spec IDs, a test ID is never reused or renumbered: a dropped test is struck through and marked `Removed in vX.Y`. The test-writing step puts the test ID and the spec IDs in each test's name or description.

### Test entries

Write each test in the format of the [test plan template](templates/testplan.md):

- **ID and title** in plain words.
- **Covers:** one or more spec IDs.
- **Level, Priority,** and with a tech spec **Under test** (and **Platform**, if there are several).
- **Given / When / Then:** the setup, the action and the observable result, exact enough that two people would write the same assertion. Quote messages and values from the spec.
- **Fakes:** what is faked and how it behaves.
- **Data:** the inputs, especially boundary values (for "max 254 characters": 253, 254, 255).
- **Notes:** why this level, anything tricky.

Group tests under headings that follow the spec's sections (Validations, States, Error cases ...).

### Rules that can't be automated

Some rules are better checked by a person (matching a Figma design by eye, the feel of an animation, a screen reader announcement on a real device). List each in "Checked by hand" with the spec ID, how to check it, and why automating it isn't sensible. If part of the rule can be automated (the content description is set), test that part and check the rest by hand.

## Step 6: Coverage

Fill in the plan's coverage table: one row per spec ID, with the tests that cover it or `by hand`. Then check:

- every ID in the spec appears (removed IDs are listed as removed and need no test),
- no test covers an ID that doesn't exist,
- every `must` rule (errors, security, validation) has a `must` test.

State the line coverage target from `.trestle.yml` in the plan. It applies to the new or changed code; later steps measure it. Spec ID coverage must be 100%.

## Spec problems

List every problem in the plan's "Spec problems" section, quoting the IDs and naming the tests it blocks. Then:

- **With the developer:** show them the list and offer to fix the spec together now (using the spec-writing skill) or later. Do not edit the spec yourself. After the spec is fixed, re-read it and update the plan.
- **Delegated:** leave the list in the plan and put it first in your summary.

A plan with a blocking problem stays `draft`. A problem that blocks nothing (for example a typo in a message) can be noted without blocking.

## Without a spec

1. Ask the developer to describe the feature and what they want tested. Read the code they point to (and its existing tests) to learn what it does today.
2. If the feature is big (more than one user goal, or about 15 or more distinct behaviors), suggest writing a spec first with the spec-writing skill, and explain that tests built from a spec are easier to keep complete. The developer decides.
3. Otherwise, write down the behaviors you found as a numbered list in plain words and ask the developer to confirm, correct or extend each. Code shows what the feature does, not what it should do: never turn code behavior into a rule without their confirmation, and point out anything that looks like a bug.
4. Give the confirmed behaviors IDs in the plan's "Behaviors" section, using the usual prefixes and an area code you agree with the developer (`REQ-AUTH-001`, `VAL-AUTH-001` ...), and design tests for them as above.
5. Save the plan as `<spec_dir>/<area>/<name>.testplan.md` with `spec:` empty in the frontmatter.

Delegated without a spec: you cannot confirm anything, so read the code, list the behaviors you found as open questions for the developer to confirm, design no tests, and say in your summary that this needs the developer.

## Step 7: Review and approval

1. Re-read the plan. Fix vague Then lines, missing fakes, duplicate tests and gaps in coverage.
2. Give the developer a short summary: number of tests per level and priority, spec IDs covered, rules checked by hand, optional tests suggested, spec problems and open questions. Point them to the file.
3. Ask them to review it and say whether to approve.

Approval gate:

- A plan can be approved only when the spec is `approved` (or `implemented`), every tech spec listed in it is `approved` and written for the spec's current version, spec ID coverage is 100%, there are no blocking spec problems and no open questions (unless the developer accepts one as a risk, as with specs).
- Only the developer approves, in their own words. Never approve on your own. Delegated, you never approve.
- On approval set `status: approved`, set `approved` to today's date, set `version` (1.0 for a first approval), and add a changelog line. Optional tests the developer turned down are struck through, not deleted.
- In the same step, before or together with the status line, update every place in the plan that describes its state, so nothing still reads as draft (once a plan is approved, only its status and Changelog may change, and Claude Code's optional hooks enforce that): the Summary (no "draft", "not yet approved" or "open questions remain"), the open questions section (each one answered or accepted), and any note about the spec being draft. The same applies whenever the status changes (back to `draft` after a spec change, or `outdated`).

Statuses: `draft` → `approved` → `outdated`. A plan is `outdated` when its spec's version is newer than the plan's `spec_version`, or a tech spec next to the spec is newer than the version in `tech_specs` or missing from that list.

## Updating a test plan

When the spec changed (its `version` is newer than the plan's `spec_version`), or a tech spec was added or changed (its version isn't the one in the plan's `tech_specs`):

1. Read the spec's changelog entries since `spec_version`. They list every ID added, changed or removed.
2. For each **added** ID, design new tests (next free test numbers). For each **changed** ID, revise the tests that cover it and mark them changed. For each **removed** ID, strike through the tests that covered only that ID and mark them `Removed in vX.Y`; tests that also cover other IDs just drop the removed one from Covers. For a tech spec, read its changelog the same way and revise only the tests whose Under test line, fakes or migration it touches; its changes never alter what a test expects, unless the spec changed too.
3. Re-check coverage and spec problems for the whole spec, not only the changed IDs.
4. Set `spec_version` to the spec's version and `tech_specs` to the current versions, set the plan back to `draft`, bump the plan version (minor for added or revised tests, major when tests are removed or their expected result changes), and add a changelog line listing every test ID added, changed or removed. That list tells the test-writing step what to change.
5. Re-approve with the same gate as above.

## Finishing

With the developer: end with the file path, its status, the coverage result and the number of open questions and spec problems. If it is approved, mention that the next step is writing the tests from it.

Delegated: return a short summary in this order, and nothing else:

1. The plan's path and status.
2. Spec problems, each with its IDs and the tests it blocks.
3. Open questions for the developer.
4. Counts: tests per level and priority, spec IDs covered of total, rules checked by hand, optional tests suggested.
5. The tech specs used, with their versions (or "no tech spec"), and anything you assumed (missing settings, a draft spec).
