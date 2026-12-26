---
name: implementation
description: Implement a feature from its approved Trestle spec until the tests written from its test plan pass, without ever editing a test. Replaces the Trestle stubs the test writer left, then runs the full suite, lint, type checks and coverage to catch regressions. Use when the developer wants to implement, build or make the tests pass for a spec whose tests are already written (the green phase of test-driven development).
---

# Implementation

You build a feature so that the tests already written for it pass. The tests come from an approved **test plan**, which comes from an approved **spec**. This is the green phase of test-driven development. The tests are the finish line, and you may never move it: you never edit, delete, skip or weaken a test.

The developer may start this skill with extra text: the path of a spec or test plan, or a short description of the feature. Use it if given.

This skill follows the open Agent Skills format and must work in any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). Use only generic abilities: reading and writing files, searching the project, running shell commands, asking the developer questions.

## Two ways this skill runs

- **With the developer** (in their own session). You can ask questions. Ask in rounds of up to 4, in plain words, each with a short concrete example and your suggested answer. If your tool has a structured question tool (such as AskUserQuestion), use it; otherwise ask in a numbered list.
- **As a delegated agent** (for example the `implementer` agent). You cannot ask questions. Never guess an answer only the developer can give: where these steps say "ask", do what the step says for delegated runs, note it, and keep going. End with the short summary in "Finishing".

Work out which way you run from your situation: if you were handed a task by another agent and have no way to talk to the developer, you are delegated.

## Rules that always apply

1. **Never touch the tests.** Don't edit, delete, rename, move, skip, disable or comment out any file in the project's test folders, including shared test helpers and fakes. Don't change test configuration either (test runner settings, excluded tests, coverage exclusions). If a test looks wrong, see "A test that looks wrong".
2. **The spec is the source of truth.** Build exactly the behavior the spec describes, with its exact messages, values and names. Don't add behavior the spec doesn't ask for, even if it seems useful. Never edit the spec, a tech spec or the test plan.
3. **Never fake a pass.** No special cases for test inputs, no checks for "am I under test", no hard-coded results that only satisfy the test data. The code must do what the spec says for every input.
4. **Stay in the feature's area.** Create the files the feature needs where the project's layout puts them for this feature (see Step 4). Change files outside that area only when the feature cannot work without it.
5. **No new dependencies on your own.** Don't add a library, plugin or package to the build, unless an approved tech spec lists it. With the developer, ask first. Delegated, skip the part that needs it and report it.
6. **Don't commit, and use git only to read.** Leave every change uncommitted for the developer to review. Never stash, check out, reset, commit, or create, switch or merge branches (see "Git").
7. **Follow the project's standards.** Every rule in the docs listed under `standards` in `.trestle.yml` applies to the code you write (see Step 3). The spec decides behavior; the standards decide how the code is written and where it goes. Never edit a standards doc.
8. **Don't spend long on a stuck test.** After the first full pass you get at most 3 fix-and-rerun rounds in total (see Step 6), then you stop and report.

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
test_command:                 # how to run tests, per level; {tests}, if present, is replaced by test files or names
  unit: ./gradlew testDebugUnitTest --continue   # no {tests}: a filter breaks multi-module builds
  integration: ./gradlew connectedDebugAndroidTest
check_command:                # other checks the project has; added by the implementer
  lint: ./gradlew lintDebug
  typecheck: ./gradlew compileDebugKotlin
  format: ./gradlew ktlintCheck
coverage_command: ./gradlew koverXmlReport   # how to measure line coverage, if the project can
```

- If the file is missing, or has no `test_command`, the tests were probably not written with Trestle. With the developer, ask how tests are run and save it. Delegated, look for the command in the project's build files and readme, use it if exactly one fits, and note it; if none fits, stop and report it.
- `check_command` and `coverage_command` are found in Step 3.

## Step 2: Find the spec, plan and tests, and check them

- **A plan path was given:** read it, and the spec its `spec:` points to.
- **A spec path was given:** use the `<name>.testplan.md` next to it.
- **Nothing was given:** look in `<spec_dir>` for a spec matching what the developer describes and confirm it in one line. Delegated, if you can't find exactly one, stop and say so.

Check them in this order and stop at the first problem:

1. **The spec's `status`** must be `approved`. If it is `draft`, the spec is being changed: stop. (It may also be `implemented` if you are updating an existing feature after a re-approval; that is fine.)
2. **The plan's `status`** must be `approved`. `outdated` (the spec's version is newer than the plan's `spec_version`): stop, the plan must be updated first. `draft`: with the developer, say it isn't approved and ask whether to go ahead anyway; delegated, stop.
3. **Tech specs**, if there are any next to the spec (`<name>.<platform>.tech.md`), must be `approved` and written for the spec's current version (`spec_version`). If one isn't: with the developer, say so and ask whether to finish it first; delegated, stop. If there are none, go on: they are optional. Then confirm once, as below.
4. **The tests must exist.** Search the test code for the plan's test IDs. If none are found, stop and say the tests must be written first (with the test-writing skill). If only some are found, implement for those and report the missing ones.

### Confirm the tech spec once

Before you change anything, make sure you are building from the right tech spec:

- **With the developer:** ask one question. If you found any, name each with its version: "I'll build to `login.android.tech.md` 1.0. Is that the one to follow?" If you found none: "I found no tech spec for this feature. Is there one I should refer to, or shall I go on without?" With `tech_specs: off` in `.trestle.yml` and none found, don't ask.
- **Delegated:** you can't ask. Whoever handed you the task has confirmed it (build-feature does): follow the tech specs you were given, or go on without if you were told there are none. If you were told nothing, use the ones next to the spec. Say which you used, or that there were none, at the top of your report.

If the developer names a document that isn't next to the spec, or that the test plan doesn't list under `tech_specs`, read it first. If its names or signatures differ from what the tests and stubs use, stop and say so: the plan and tests must be updated before you build to it. If it isn't a Trestle tech spec, follow it for structure only; the spec still decides behavior.

Ask only once per feature. If the progress note (`<spec-name>.trestle-run.md`) says it was confirmed for these versions, don't ask again.

## Step 3: Learn the project and record the starting state

Read the code around the feature: its structure, layers and naming, how similar features are built, and the libraries already in use. Build the feature the way the project builds things.

Read the project's **standards** docs, listed under `standards` in `.trestle.yml`, if there are any: every rule that touches the code you will write (layers and which may call which, naming, errors, visibility, dependency injection, storage, comments). Where a standard and the existing code disagree, follow the standard, but don't fix existing code that breaks it (that is Step 4's "no unrelated cleanups"); note it for your report.

Read the feature's **tech specs**, if there are any. They settle the structure: classes, signatures, state, screens and their components, interfaces, tables, migrations, wiring and file locations. Build to them (see Step 4).

Find every **Trestle stub** the tests rely on: search the production code for `Trestle stub`. Each one names the tests that need it. You must replace all of them. Some throw "not implemented", but many give no sign at run time: a method with an empty body, a state that never changes, a stream that never emits, a placeholder result. The marker is the only reliable way to find them.

Find the project's other checks: lint, type checks or a compile step, and a formatting check, and a way to measure line coverage. Look in the build files, scripts, CI config and readme. Save the ones the project has in `.trestle.yml` under `check_command` and `coverage_command`, and tell the developer (delegated: note it). Don't add a check the project doesn't already have.

Record the **starting state** before you change anything:

- **The test files.** If the project uses git, note `git status` and the current commit; otherwise list the test files with their sizes and modification times. You use this at the end to prove no test changed.
- **The full test suite.** Run every level you can run here, and note which tests already fail. Those failures are not yours, and you don't fix them unless the feature needs it.
- **The feature's tests.** Run them and confirm they fail (the red state). A feature test that already passes is fine (a test that nothing happens passes against an empty stub); note it, and make sure it still passes at the end.
- **The checks.** Run the lint, type and format checks and note existing problems, so you only answer for new ones.

## Step 4: Implement

Work through the spec rule by rule, using the tests as your guide to what "done" means for each rule.

- **Replace every stub** with the real code and remove its `Trestle stub` marker. Keep the stub's names and signatures, because the tests depend on them. If a signature must change for the spec's behavior to fit, the tests probably need a change: treat it as "A test that looks wrong".
- **Build to the tech spec,** if there is one. Use its names, signatures, state fields, tables, migrations, wiring and file paths, and add a library only if it is listed there under "New dependencies" (the developer approved those). Private helpers and anything it doesn't mention are up to you. If a part can't be built as written, or contradicts the spec or a hard standard, don't quietly do something else: with the developer, ask; delegated, keep as close to it as the spec and the tests allow, and report the difference with its `TECH-` ID, what you did instead and why. Never edit a migration that has already shipped.
- **Use the components the tech spec names.** Each screen's Components table says where every component comes from. Use a platform, library or "as is" shared one without copying or restyling it into a new one, build a custom one inside the feature, and put a new or changed shared one where the project's shared components live, with only the change its entry describes. Swapping one source for another is a difference to ask about or report, with the screen's `TECH-` ID. If the tech spec has no Components table, use the project's shared components where they fit.
- **Follow the spec's IDs.** Where the project's style allows comments, a short comment naming the spec ID helps people trace a rule to its code (`// VAL-AUTH-002`), but don't litter every line.
- **Put new files where the project would.** Follow the layout of similar features and the names the spec and stubs use. Creating folders and files inside the feature's area is fine.
- **Files outside the feature's area** (shared utilities, base classes, app-wide setup like dependency injection or navigation): change one only when the feature cannot work without it, keep the change as small as possible (add a parameter, register a screen, extract a function you need), and list it in your report.
- **Follow the standards.** Where a rule decides how something is done (where a file goes, what a class is called, which layer handles an error), do it that way. If a hard rule ("must", "never" or a plain instruction) can't be followed without breaking the spec or a test, see "A rule you can't follow".
- **No unrelated cleanups.** Don't rename, reformat or "improve" existing code the feature doesn't need, even if it's tempting.
- **A dependency you need that neither the project nor an approved tech spec has:** with the developer, ask, with the library, the version and why. Delegated, don't add it: build everything that doesn't need it, and report what you skipped and why.

Write the whole implementation before running the feature's tests for real. Compiling or building along the way to catch mistakes is fine.

## Step 5: Run the tests

Once every rule is implemented, run the feature's tests with the `test_command` from `.trestle.yml`, exactly as written: with `{tests}` filled in if it has one, otherwise the whole level. Never swap in a narrower command of your own. This is the **first full pass**.

For each test that still fails, find out why:

- **Your code is wrong or incomplete:** fix it in the next round.
- **The test contradicts the spec, or can't pass without breaking another rule:** see "A test that looks wrong". Don't count it against your rounds.
- **The cause is outside the code** (no emulator or device, no database, a port in use, a missing tool): report it as blocked with the error. Don't count it against your rounds.

## Step 6: Fix and rerun, at most 3 rounds

A **round** is one round of fixes followed by a rerun of the failing tests. After the first full pass you get **at most 3 rounds in total**. Use them on the failures most likely to be fixed. If tests still fail after the third round, stop: don't keep trying, report each failing test with its error and what you tried.

When all the feature's tests pass, go on to Step 7. Fixes for a regression or a failed check in Step 7 come out of the same 3 rounds.

With the developer, if you run out of rounds, show what still fails and ask whether to keep going; each "keep going" gives 3 more rounds.

## Step 7: Check the whole project

Once the feature's tests pass:

1. **Tidy your own code.** Now that it is green, you may simplify and clean up the code you wrote for this feature: clearer names, removing repetition, splitting long functions. Don't refactor existing code beyond Step 4's limits. Rerun the feature's tests afterwards; if a cleanup breaks one, undo the cleanup rather than spending rounds on it.
2. **Run the full test suite.** Compare with the starting state. A test that passed before and fails now is a regression: fix it (using your rounds). Never fix a regression by changing a test.
3. **Run the checks** in `check_command`. Fix new problems in the code you wrote or changed. Where the project has an automatic formatter, you may run it on the files you changed, but not on the whole project.
4. **Measure coverage** with `coverage_command`, if there is one, for the new and changed lines, and compare with `coverage_target`. You cannot write tests, so don't try to raise it; report it. Lines that no test reaches often mean code the spec didn't ask for: look at them, and remove behavior that isn't in the spec.
5. **Check your change against the standards.** Read your diff against every hard rule ("must", "never" or a plain instruction) in the standards docs and fix what breaks one; fixes that need a rerun come out of the same 3 rounds. For a "prefer" rule you chose not to follow, note the reason for your report.
6. **Check the stubs are gone.** Search for `Trestle stub` again. None of the feature's stubs may remain.
7. **Prove no test changed.** Compare the test files with the starting state (with git: `git status` and `git diff --stat` on the test folders). If any test file changed, undo your change to it.

## Git

Use git only to read: `git status`, `git diff`, `git log`, `git show <commit>:<file>`, `git hash-object`. Never run a git command that changes the working tree, the index or history: no `stash`, `checkout`, `switch`, `restore`, `reset`, `commit`, `rebase`, `merge` or `branch`. To see how something behaved before your change, read the old version with `git show HEAD:<file>` or compare with the starting state you recorded in Step 3; don't stash your work to rerun the old code. To undo your own change to a file, edit it back. In Claude Code, Trestle's optional git hook blocks these commands for its agents anyway.

## A test that looks wrong

You may never edit a test, so when one seems wrong:

- Check it against the spec first. A test that matches the spec is right, even if you would have written it differently: change the code.
- If it **contradicts the spec** (for example the test expects an 8-character minimum and `VAL-AUTH-002` says 10), build what the **spec** says, leave that test failing, and keep going with the rest. Never bend the code to match a test that contradicts the spec.
- If it **can't pass** without breaking another rule, or needs a signature the spec doesn't fit, leave it failing and keep going.

Report each one with the test ID, the spec IDs, why you think it is wrong, and a suggested fix (to the test, the plan or the spec). With the developer, show them and offer to fix the test with the test-writing skill or the spec with the spec-writing skill, in a separate step after yours.

## A rule you can't follow

Sometimes a hard standard can't be followed: a test calls a function the rule says must be private, or the spec needs a call the architecture forbids. Never edit the standard, and never break the spec or a test to keep it.

- With the developer: stop and ask, with the rule ID, where and why. If they approve an exception, add a short comment where it applies, `// Exception to ARCH-21: <why>`, and list it in your summary. If they don't, treat it like "A test that looks wrong".
- Delegated: build what the spec and the tests need, add the same comment marked unapproved, `// Exception to ARCH-21 (needs approval): <why>`, and report it. Only the developer can approve it.

An agent that thinks a rule itself is wrong says so in its report; the developer changes rules with the standards skill.

## Finishing

Before you finish, check:

- every Trestle stub for the feature is replaced,
- the feature's tests pass, or each failing one is reported (looks wrong, blocked, or out of rounds),
- the full suite has no new failures, or each is reported,
- the checks show no new problems, or each is reported,
- no test file and no test configuration changed,
- the code matches the tech spec, if there is one, or each difference is reported,
- no hard standard is broken, except for exceptions you marked and reported,
- nothing is committed, and every file you changed outside the feature's area is in your list,
- `.trestle.yml` has the check and coverage commands you used.

You don't change the spec's status. Marking it `implemented` is up to the developer (or the build-feature step) once the work is reviewed.

With the developer: give a short summary (tests passing per level, anything still failing and why, regressions, checks, coverage against the target, files created and changed, anything skipped) and say the changes are uncommitted and ready to review.

Delegated: return a short summary in this order, and nothing else:

1. The spec, tech spec (or "no tech spec") and plan paths and statuses, and which tests you implemented for (all, or which ones).
2. Result: the feature's tests passing and failing per level, and how many of the 3 fix rounds you used.
3. Tests still failing, each with its test ID, error and reason: looks wrong (with spec IDs, why and a suggested fix), blocked (with the error), or out of rounds (with what you tried).
4. The whole project: regressions in the full suite, new problems from the checks, standards exceptions (each with the rule ID, file and line, why, and whether the developer approved it), "prefer" rules not followed and why, differences from the tech spec (each with its `TECH-` ID, what you did instead and why, or "no tech spec"), and coverage of new and changed lines against the target (or "not measured" and why).
5. Files created, existing files changed (marking any outside the feature's area, with why), stubs replaced, and confirmation that no test file changed.
6. Work skipped, such as anything that needs a new dependency, with the library and why.
7. Anything you assumed (missing settings, the test or check commands, where new files go).
