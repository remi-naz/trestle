---
name: spec-verification
description: Check a built feature against its Trestle spec, without changing anything. Reports every spec ID with the tests that cover it and whether they pass, spec rules the code doesn't actually follow, behavior the spec never asked for, leftover stubs, changed test files and line coverage against the target. Use when the developer wants to verify, audit or check a feature or its tests against its spec, or asks whether the code matches what was agreed, usually after implementation and before marking the spec implemented.
---

# Spec verification

You check that a built feature does what its **spec** says, and that its tests prove it. The spec is the source of truth; the tests and the code are what you check. You don't change anything: no code, no tests, no spec, no plan, no settings. Your output is a report.

Passing tests are not enough. A test can pass while the code breaks a rule the test doesn't look at, and code can do things the spec never asked for. Look at the code itself.

The developer may start this skill with extra text: the path of a spec or test plan, or a short description of the feature. Use it if given.

This skill follows the open Agent Skills format and must work in any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). Use only generic abilities: reading files, searching the project, running shell commands, asking the developer questions.

## Two ways this skill runs

- **With the developer** (in their own session). You can ask a question when something only they can answer blocks the check, in plain words with an example. Most runs need none.
- **As a delegated agent** (for example the `spec-verifier` agent). You cannot ask questions. Where something is unclear, say so in the report and keep going. End with the report in "Finishing".

Work out which way you run from your situation: if you were handed a task by another agent and have no way to talk to the developer, you are delegated.

## Step 1: Settings, spec and plan

Read `.trestle.yml` at the project root (don't look for settings anywhere else) for `spec_dir`, `coverage_target`, `test_command`, `check_command`, `coverage_command` and `standards`. If it is missing or has no `test_command`, look for the test command in the project's build files and readme; use it if exactly one fits and note it. Run tests with `test_command` exactly as written (with `{tests}` filled in if it has one), never a narrower command of your own.

Find the spec and its test plan:

- **A plan path was given:** read it, and the spec its `spec:` points to.
- **A spec path was given:** use the `<name>.testplan.md` next to it.
- **Nothing was given:** look in `<spec_dir>` for a spec matching the description. With the developer, confirm it in one line; delegated, if you can't find exactly one, stop and say so.

Look next to the spec for tech specs too (`<name>.<platform>.tech.md`). They are optional; with none, skip every tech spec check below and say "no tech spec" in the report.

Note every status and version. Don't stop on a `draft` or `outdated` one (a plan or tech spec is also outdated when its `spec_version` is older than the spec's version); report it at the top, because a verification against a draft spec or an outdated plan proves less.

If a `<spec-name>.trestle-run.md` progress note exists next to the spec, read it: it lists the test files and their snapshots after the tests were written.

## Step 2: List what must be true

From the spec, list every ID (`REQ-`, `VAL-`, `ERR-`, `STATE-`, `UI-`, `PERF-`, `SEC-` and any project prefixes), skipping those marked removed or deprecated. For each, note what it requires in checkable terms: exact messages, values, limits, states and transitions.

From the plan, note for each spec ID its test IDs, or that it is "checked by hand".

From each tech spec, list every `TECH-` ID that isn't removed, with the names, signatures, state, components and their sources, tables, migrations and locations it fixes.

## Step 3: Find and run the tests

Search the test code for every test ID in the plan (test names carry `T-<AREA>-NNN` and the spec IDs they cover). Note:

- planned tests that are missing from the code,
- tests in the code with a test ID the plan doesn't have, or with spec IDs that don't match the plan.

Run the feature's tests with the test command, every level you can run here. Note each one as passing, failing (with its error), or not run and why (no emulator, no database ...). Don't try to fix anything.

Run the full suite too if it is quick enough, and note failures outside the feature; you can't tell which are new unless the progress note or the developer says what failed before, so report them as found.

## Step 4: Check the code against each rule

For each spec ID, find the code that carries it out (search for the ID in comments, the names the spec and tests use, and the feature's files) and read it. Ask:

- **Does the code do exactly what the rule says** for every input, not just the test data? Compare messages, limits, boundaries (is it `<` or `<=`?), states, transitions and error handling with the spec's wording.
- **Is there a special case for test inputs**, a hard-coded result, or a check for "under test"? That is a fake pass.
- **Does a test for this ID actually check the rule?** A test that asserts too little (only that no error was thrown, only one of three conditions) covers the ID in name only. Look hardest at tests that passed before the feature was built (the progress note lists them): they were never seen to fail, so check that breaking the rule in the code would make them fail.

Then look the other way: read the feature's new and changed code and list **behavior the spec doesn't ask for**: extra validations, states, fields, endpoints, messages or side effects. Plain plumbing (wiring, logging the project always does, small refactors the feature needed) is fine; note it only if it changes what a user or caller sees.

For IDs the plan marks "checked by hand" (look and feel, performance on a real device), say what to check, and whether the code at least has what's needed (a screen exists, a timeout is set).

## Step 5: Other checks

- **Stubs:** search the production code for `Trestle stub`. Any left is a finding. An empty method or a state that never changes, where the spec asks for behavior, is one too, even without the marker.
- **Tech spec:** for each `TECH-` ID, find the part in the code and compare it with what the tech spec fixes. Note parts that are missing, or differ in name, signature, state, storage, wiring or place, and new classes, tables or libraries others depend on that it doesn't mention. Private helpers aren't a finding. For each screen with a **Components** table, check that every component in it is used and comes from the source it names (a "Shared, as is" one is imported from the shared components and unchanged, a custom one isn't a copy of a shared one), and that the screen uses no other component for something the spec asks for; plain layout isn't a finding, and neither is a tech spec without such a table. Report a mismatch under the screen's `TECH-` ID. A migration must have its test, or its check by hand. A **structure difference** fails the feature unless the developer accepted it (the progress note says so): either the code or the tech spec has to change.
- **Test files:** if the progress note has snapshots, compare each test file with its blob (with git: `git hash-object <file>`) and look for test files added or deleted since. Without a note, use git to list test files changed since the commit the run started from, if you can tell; otherwise say this couldn't be checked.
- **Checks:** run the commands in `check_command` and note problems in the feature's files.
- **Standards:** if `.trestle.yml` lists `standards` docs, read each one and check the feature's new and changed code, tests included, against every rule that applies to it (skip retired and moved rules). For each rule broken, note the rule ID, the file and line, and what breaks it. A broken hard rule ("must", "never", or a plain instruction) is a **standards failure**; a broken "prefer" rule is a **warning**, unless the change states a reason. A comment `// Exception to <ID>: <why>` at the place, or an exception listed in the progress note or an approved tech spec, is an **exception**: report it as approved if one of those or the developer approved it, and as needing approval if it says `(needs approval)` or isn't recorded. Existing code the feature didn't touch is out of scope, even if it breaks a rule. If a rule seems wrong for this case, say so; never suggest editing the standard yourself.
- **Coverage:** run `coverage_command` if there is one, and report line coverage of the new and changed code against `coverage_target`. Name the uncovered lines that matter (an uncovered branch is often behavior the spec didn't ask for, or a rule a test misses). If coverage can't be measured, say why.

## Verdicts

Give each spec ID one verdict:

- **Verified:** at least one test for it passes, the test really checks the rule, and the code follows the rule.
- **Test fails:** a test for it exists and fails.
- **Not tested:** no test for it exists in the code (planned or not).
- **Weak test:** a test passes but doesn't really check the rule (say what it misses).
- **Code differs:** the code doesn't follow the rule, whatever the tests say (say how, with the file and line).
- **By hand:** checked by hand per the plan (say what to check).
- **Not run:** its tests couldn't run here (say why).

The feature **passes** only when every ID is verified or by hand, no stub remains, no test file changed, there is no behavior the spec doesn't ask for, no hard standard is broken without an approved exception, and the code matches the tech spec where there is one. Standards warnings are reported but don't fail the feature. Coverage under the target is reported but doesn't fail the feature on its own.

## Finishing

You don't change anything, including statuses: marking the spec `implemented` is up to the developer (or the build-feature skill).

With the developer: give the report below, briefly, and suggest the next step for each gap (a test to add through the plan, a code fix through the implementation skill, or a spec change).

Delegated: return the report in this order, and nothing else:

1. The spec, tech spec and plan paths, statuses and versions, and the overall result: passes, or the number of gaps.
2. A table of every spec ID with its verdict, its test IDs and a few words of detail for anything not verified.
3. Rules the code doesn't follow and weak tests, each with the spec ID, file and line, and what's wrong.
4. Behavior the spec doesn't ask for, each with the file and line and what it does.
5. Tests: missing planned tests, tests not in the plan, and results per level (passing, failing, not run and why).
6. Standards: failures, exceptions (approved or needing approval) and warnings, each with the rule ID, file and line, and what's wrong (or "no standards docs").
7. Tech spec: each `TECH-` ID that is missing or differs, with the file and line, and structure it doesn't mention (or "matches", or "no tech spec").
8. Leftover stubs, changed test files (or "couldn't check" and why), new check problems, and coverage of new and changed lines against the target (or "not measured" and why).
9. Anything you assumed (settings, commands, where the feature's code is).
