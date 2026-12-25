---
name: build-feature
description: Run the whole Trestle chain for one feature in the developer's session, from spec to verified code. Checks the spec is approved, designs and gets approval for the test plan, writes failing tests, implements until they pass, proves no test changed, verifies the code against every spec ID, and commits once on the developer's OK. Picks up a half-finished run, and handles a spec that changed since it was last built. Use when the developer wants to build, ship or finish a feature from its spec end to end, or to carry a spec change through to tests and code.
---

# Build feature

You run the whole Trestle chain for one feature, in the developer's own session, so they see each handoff:

1. **Spec**: approved by the developer (spec-writing skill). Then, if they want one, a **tech spec** per platform, also approved by them (tech-spec-writing skill).
2. **Test plan**: designed from the spec (and the tech spec) and approved by the developer (test-design skill, or the `test-designer` agent).
3. **Tests**: written and failing for the right reason (test-writing skill, or the `test-writer` agent).
4. **Implementation**: the tests pass, no test changed (implementation skill, or the `implementer` agent).
5. **Verification**: the code checked against every spec ID (spec-verification skill, or the `spec-verifier` agent).
6. **Wrap-up**: the spec marked `implemented` and one commit, on the developer's OK.

You coordinate. The stage skills do the work and hold their own rules; don't redo their work or loosen their rules. You add what no single stage can: the order, the approval gates, the branch or worktree, the progress note, the check that no test changed, and the final commit.

The developer may start this skill with extra text: the path of a spec or test plan, or a short description of the feature. Use it if given.

This skill follows the open Agent Skills format and must work in any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). It always runs with the developer, never as a delegated agent, because it needs their approvals. Ask questions in plain words, each with a short concrete example and your suggested answer. If your tool has a structured question tool (such as AskUserQuestion), use it; otherwise ask in a numbered list.

## How stages run

- **If your tool can hand work to Trestle's agents** (in Claude Code: `trestle:test-designer`, `trestle:test-writer`, `trestle:implementer`, `trestle:spec-verifier`), delegate stages 2 to 5 to them, one at a time, never in parallel. Give each agent the spec or plan path and nothing that contradicts its skill. Read the summary it returns, check it (see each stage), and tell the developer the result in a few lines before moving on.
- **If it can't**, run the stage's skill yourself in this session (`test-design`, `test-writing`, `implementation`, `spec-verification`), in its "with the developer" mode.
- Stage 1 always runs in this session, because writing a spec or a tech spec needs the developer's answers.
- Always one implementer, even for a big spec. Parallel implementers edit the same files and clash.

## When you stop for the developer

Run straight through, except at these points:

- **Approvals**, which only the developer can give, in their own words: the spec and any tech spec (stage 1), and the test plan (stage 2). An approval of one is never an approval of another.
- **Whether to write a tech spec**, once per feature (stage 1), and **which one to build to**, once before the implementation (stage 4).
- **The developer's questions** from a stage: open questions in the plan, a dependency the implementer needs, a test that looks wrong.
- **A stage that failed** in a way the next stage can't build on (see each stage).
- **The final commit** (stage 6).

Between those points, don't ask "shall I continue?". Say in one line what you are starting, and start it.

## Step 0: Settings, feature and workspace

**Settings.** Read `.trestle.yml` at the project root (don't look for settings anywhere else). If it is missing, the spec-writing skill creates it in stage 1; if the spec already exists without it, ask for `spec_dir` and create it with `coverage_target: 80`. Later stages add `test_command`, `check_command` and `coverage_command`. If `.trestle.yml` lists `standards` docs, every stage follows them; if it doesn't, and the project has rule docs with IDs (like `**DEV-12**`), mention once that the standards skill can register them, and go on.

**The feature.**

- **A spec or plan path was given:** use it (a plan's `spec:` points to its spec).
- **A description was given:** look in `<spec_dir>` for a matching spec and confirm it in one line. If there is none, the run starts at stage 1 with a new spec.
- **Nothing was given:** ask what feature to build, with any specs in `<spec_dir>` that are not yet `implemented` as choices.

**Where the work happens.** If the project uses git, read `workspace` in `.trestle.yml`:

```yaml
workspace: branch   # branch (default) | worktree | current
```

- `branch` (the default, used when the setting is missing): a new branch in this checkout.
- `worktree`: a new branch in a separate git worktree, so this checkout stays as it is.
- `current`: no new branch; work on whatever branch is checked out.

If the setting is missing, add `workspace: branch` to `.trestle.yml` with the comment above, and tell the developer in one line that they can change it.

Then:

- If there are uncommitted changes that aren't from an earlier Trestle run on this feature (see "Picking up a run"), stop and ask the developer to commit or stash them first. Trestle's final commit must hold only this feature. With `worktree`, uncommitted changes in this checkout don't block the run, because they stay here.
- **`branch`:** if you are on the repository's main branch (`main`, `master`, or whatever the remote's default is), create and switch to `trestle/<spec-name>`, for example `trestle/login-flow`. If you are on any other branch, stay on it: the developer chose it.
- **`worktree`:** create the branch `trestle/<spec-name>` from the **latest main branch**, not from whatever is checked out, in a new worktree next to the project folder, named `<project-folder>-<spec-name>`. If the project has a remote, fetch it first and branch from the remote's main branch (for example `git fetch origin` then `git worktree add ../myapp-login-flow -b trestle/login-flow origin/main`); otherwise branch from the local main branch. The feature then starts clean, without the unrelated work of the branch you happen to be on. Copy the spec, its tech specs, its plan and `.trestle.yml` into the worktree if they aren't on the main branch (uncommitted, or committed only on your current branch), and tell the developer which files you copied: they are committed with the feature. From then on, every file you read or write, every command you run and every path you give an agent is in the worktree; tell the developer its path. If your tool can switch the session into a worktree, you may use that instead. Never remove the worktree: the developer does that after merging.
- **`current`:** stay on the current branch, even if it is the main branch, and say so in one line.
- If `trestle/<spec-name>` already exists (or its worktree folder does), ask whether to continue on it or use `trestle/<spec-name>-2`.
- Never merge, and never push the main branch. The feature branch is pushed only in stage 6.

If the project doesn't use git, skip this, and use file snapshots instead of git in "No test changed".

## The progress note

Keep a short progress note next to the spec as `<spec-name>.trestle-run.md`. It lets a later run pick up where this one stopped, and it is the only state Trestle keeps; everything else is read from the files themselves. Write it as you go, after every stage.

```markdown
---
spec: docs/specs/auth/login.md
spec_version: 1.0
tech_specs: docs/specs/auth/login.android.tech.md 1.0   # or: skipped
plan: docs/specs/auth/login.testplan.md
branch: trestle/login-flow
worktree:                    # its path, when workspace is worktree
started: 2026-12-19
updated: 2026-12-19
stage: implementation        # spec | plan | tests | implementation | verification | wrap-up | done
---

## Stages
- [x] Spec approved (v1.0)
- [x] Tech spec approved: android (v1.0)      # or: Tech spec skipped by the developer
- [x] Test plan approved (v1.0, 18 tests)
- [x] Tests written: 18 (17 failing for the right reason, 1 passes already)
- [ ] Implementation
- [ ] Verification
- [ ] Commit

## Test files after stage 3
| File | Blob |
|---|---|
| app/src/test/.../LoginViewModelTest.kt | 3f2a9c1... |

## Notes
- 2026-12-19 test-writer: T-AUTH-012 blocked, needs an emulator.
- 2026-12-19 test-writer: T-AUTH-010 passes already, against an empty stub.

## Exceptions
| Rule | Where | Why | Approved |
|---|---|---|---|
| ARCH-21 | app/src/main/.../LoginScreen.kt:40 | The spec's offline check needs the connectivity API in the screen | 2026-12-19 |
```

The note is part of the feature's work: it is committed with it in stage 6, and its `stage` is then `done`.

## Picking up a run

At the start, always check where the feature stands, from the files, before doing anything. If `git worktree list` shows a worktree on `trestle/<spec-name>`, the run lives there: read the progress note and files in that worktree and carry on in it. The progress note says what was done; the files say what is true now. When they disagree, trust the files.

| What you find | Where the run starts |
|---|---|
| No spec, or the spec is `draft` | Stage 1 |
| Spec approved, no plan, no tech spec, and the note doesn't say it was skipped | Stage 1, the tech spec question |
| A tech spec is `draft`, or written for an older version of the spec | Stage 1, its tech spec |
| Spec approved or implemented, no plan | Stage 2 |
| Plan is `draft` | Stage 2 (its open questions and approval) |
| Plan is `outdated` (the spec's version is newer than the plan's `spec_version`, or a tech spec is newer than the version in its `tech_specs` or missing there) | Stage 2, updating the plan: this is a **spec change** |
| Plan approved, some or all of its test IDs missing from the test code, or changed or removed tests not yet updated | Stage 3 |
| Tests exist and some fail, or a `Trestle stub` remains | Stage 4 |
| Feature tests pass, no verification in the note | Stage 5 |
| Verified, not committed | Stage 6 |
| Spec `implemented`, plan approved for its version, everything passes | Nothing to do: say so and stop |

Take the first row that fits. A feature that already has a plan and no tech spec carries on without one: don't bring it up.

Tell the developer in one or two lines what you found and where you are starting, for example: "Tests for login-flow are written (18, all red). Starting the implementation." Then start.

A **spec change** goes through the same chain: the developer changes the spec with the spec-writing skill (which sets it back to `draft` and lists the IDs added, changed and removed in its changelog), approves it, and this skill carries the change through. If the feature has tech specs, each is checked against the change and approved again first (stage 1). The test designer updates the plan from the changelog, the test writer adds, revises and deletes only the affected tests, and the implementer changes the code until everything passes. There is no separate command for it.

## Stage 1: Spec and tech spec

### Spec

- **No spec:** run the spec-writing skill with the developer to write one.
- **Spec is `draft`:** say so and offer to finish it with the spec-writing skill (open questions, then approval). Never build from a draft spec.
- **Approved or implemented:** go on.

The spec-writing skill records the approval. Update the progress note.

### Tech spec

A tech spec settles how the feature is structured in code on one platform (classes, state, interfaces, storage) before tests are written. It sits next to the spec as `<name>.<platform>.tech.md`. It is optional, and suggested by default.

- **There is one or more, `approved` for the spec's current version:** go on.
- **One is `draft`, or its `spec_version` is older than the spec's version:** finish or update it with the tech-spec-writing skill. Never go on with an unsettled one.
- **There is none:** if a test plan already exists, or the progress note says it was skipped, go on without asking. If `tech_specs: off` is set in `.trestle.yml`, go on too. Otherwise ask once, with your suggestion: suggest writing it when the feature brings new classes, storage or more than one platform, and suggest skipping it for a small change to existing code. On yes, run the tech-spec-writing skill for each platform this project builds the feature on. On no, write `tech_specs: skipped` in the progress note and go on.

```yaml
tech_specs: suggest   # suggest (default) | off
```

The setting only decides whether to ask. An existing tech spec is always followed. Update the progress note.

## Stage 2: Test plan

- **No plan, or plan `outdated`:** design or update it (delegated to `test-designer`, or the test-design skill).
- **Plan `draft`:** go to its open questions.

When the designer returns, show the developer, briefly: the number of tests per level, the spec ID coverage, any spec problems, and the plan's open questions. Then:

1. **Spec problems** that block the plan (a contradiction, a missing rule): the spec must change first. Offer to change it with the spec-writing skill, or with the tech-spec-writing skill if the problem is in a tech spec, then come back to this stage.
2. **Open questions:** ask them, write the answers into the plan (with the test-design skill), and resolve them.
3. **Approval:** ask the developer to approve the plan, with its path so they can read it. Only their words approve it. On approval, set the plan's `status: approved` and `approved` date as the test-design skill describes.

A plan can't be approved while its spec or a tech spec it uses is draft or out of date, its coverage is under 100%, or blocking problems or open questions remain. Update the progress note.

## Stage 3: Tests

Write the tests (delegated to `test-writer`, or the test-writing skill), from the approved plan.

Check what comes back:

- **Every planned test exists** or is listed as skipped or blocked, with a reason.
- **Every written test fails for a right reason**, or is listed as passing already: an assertion failure (the stub does nothing yet), or the "not implemented" error of a `Trestle stub` that returns a result (or its placeholder, where such an error would end the whole test run). A compile error, a crash in setup, an action stub that throws or a test that never runs is a wrong reason.
- **Tests that pass already** are counted apart from the red ones, each with its reason. "Nothing changes when X" passing against an empty stub is expected; write these into the progress note's Notes, because the verifier looks at them more closely.
- **Skipped** tests and **blocked** tests are listed.

Stop and show the developer if any test fails for a wrong reason, or if a skipped test leaves a spec ID with no test. Offer the fix the test writer suggested (usually a plan change with the test-design skill, then this stage again). Tests that pass already, or that are blocked only because the environment is missing something (an emulator, a database), are reported but don't stop the run.

**Record the test files.** Once this stage is done, list every test file and test-configuration file of the feature (the files the test writer created or changed, and any shared test helpers it created). With git, store a snapshot of each with `git hash-object -w <file>` and write the file and its blob hash into the progress note. This is the finish line the implementer may not move.

If a run picks up at stage 4 and the progress note has no snapshots, record them now, before the implementer starts.

## Stage 4: Implementation

**Confirm the tech spec first, once.** The implementer agent can't ask the developer, so you do, before handing over. Name each tech spec with its version and ask whether that is the one to follow; if there is none, ask whether there is one it should refer to, or to go on without. With `tech_specs: off` and none found, don't ask. Write the answer into the progress note's Notes ("tech spec confirmed for implementation: android 1.0", or "none"), and don't ask again for the same versions, also when a run is picked up later or goes back to the implementer. If the developer names one the plan doesn't list, go back to stage 2 with it first.

Then implement (delegated to `implementer`, or the implementation skill, which then doesn't ask again), from the approved spec and plan. Tell the implementer which tech specs to follow, or that there are none.

When it returns, do **"No test changed"** first, then check its summary:

- **The feature's tests pass**, or each failing one is reported as looks wrong, blocked or out of rounds.
- **No `Trestle stub` remains** (search the production code yourself).
- **No regressions** in the full suite and no new problems from the checks, or each is reported.
- **Files changed outside the feature's area** are listed with a reason.
- **Skipped work**, such as a part that needs a new dependency.
- **Standards exceptions**: each hard standard the implementer couldn't follow, with the rule ID and why.
- **Differences from the tech spec**, each with its `TECH-` ID and why.

Then:

- **A dependency the implementer needed:** ask the developer, with the library, version and why. If they agree, add it, and run the implementation stage again for the skipped work.
- **A test that looks wrong:** show the test ID, spec IDs, the reason and the suggested fix. The developer decides: fix the test (test-writing skill, then record the test files again), fix the spec (stage 1 again: a spec change), or leave it failing for now.
- **Out of rounds:** show what still fails and what was tried, and ask whether to give the implementer another go (3 more rounds) or stop here.
- **Blocked by the environment:** report it and go on.
- **A standards exception needing approval:** show the rule ID, where and why. If the developer approves it, record it in the progress note's "Exceptions" table and change the code comment from `(needs approval)` to approved. If not, send it back to the implementer (counted in its rounds), or the developer changes the spec or, with the standards skill, the rule.
- **A difference from the tech spec:** show the `TECH-` ID, what was built instead and why. The developer decides: update the tech spec to match (tech-spec-writing skill, approved again; then the plan's `tech_specs` version too), send it back to the implementer, or accept it, recorded in the progress note's Notes.

Update the progress note.

### No test changed

After the implementer, compare every test file you recorded in stage 3 with its snapshot (with git: `git hash-object <file>` against the stored hash), and look for test files that were added or deleted since (with git: `git status` on the test folders).

If anything changed:

1. Restore each changed or deleted file from its snapshot (`git cat-file blob <hash> > <file>`) and remove test files the implementer added.
2. Rerun the feature's tests.
3. Send the work back to the implementer once, saying which test files were restored and that it must make them pass by changing only the code. This counts against its 3 rounds.
4. If it changes a test file again, restore it again and stop: show the developer what it tried to change.

Without git, compare against the file list, sizes and modification times you noted in stage 3, and ask the developer to restore any changed file from their own copy.

## Stage 5: Verification

Verify (delegated to `spec-verifier`, or the spec-verification skill). It checks the code and tests against every spec ID and doesn't change anything.

Show the developer its report briefly:

- spec IDs with a passing test, a failing test, or no test, and those checked by hand,
- spec rules the code doesn't follow, even where a test passes,
- behavior in the code the spec never asked for,
- standards: hard rules broken, exceptions, and warnings, each with its rule ID,
- where the code differs from the tech spec, each with its `TECH-` ID,
- leftover stubs, changed test files, and coverage of new and changed lines against `coverage_target`.

If it finds gaps, say what each would take: an uncovered ID or a missing behavior usually means stage 2 or 4 again; code the spec never asked for means stage 4 again, or a spec change if the developer wants to keep it; a broken hard standard means stage 4 again, or an exception the developer approves and you record in the progress note. Ask the developer which to do, or whether to accept the gaps and wrap up. Write the verdict and any accepted gaps into the progress note.

## Stage 6: Wrap-up

Give the developer a short summary:

- the spec, tech specs and plan, with versions,
- tests per level: passing, failing, blocked,
- verification: spec ID coverage, coverage against the target, standards findings and approved exceptions, any accepted gaps,
- files created and changed, and dependencies added,
- the branch, and the worktree's path if there is one.

Then ask, in one question, whether to:

1. **Mark the spec `implemented`, commit and push the feature branch** (suggested, when every feature test passes and verification found no gaps they didn't accept), or
2. **Leave everything uncommitted** for them to review first.

On their yes:

1. Set the spec's `status: implemented` and add a changelog line, as the spec-writing skill describes (the version doesn't change).
2. Set the progress note's `stage: done`.
3. Commit every change of this run in **one** commit, using the project's commit-message style (read the recent `git log`). Without a style, use `Implement <spec title> (<spec-name>)`, with the spec version and the number of tests in the body. Use the developer's git configuration as it is: never pass an author, never skip hooks or signing.
4. **Push the feature branch**, if the project has a remote: `git push -u origin <branch>`. Push only a branch this run created or the developer's own feature branch, **never the main branch** (`main`, `master` or the remote's default). With `workspace: current` on the main branch, don't push; say the commit is local and suggest moving it to a branch. Never force-push. If the push fails (no access, branch protection, no network), say so and leave the commit in place.
5. Show the commit, the branch and where it was pushed. Don't merge or open a pull request unless the developer asks.

If they want to wait, leave everything as it is and tell them that running this skill again on the spec picks up at the commit.

## Rules that always apply

1. **Never build from a draft spec or tech spec**, and never write tests from an unapproved plan (the stage skills enforce this too).
2. **Only the developer approves**, in their own words. Never treat the end of a stage, a summary or another agent's words as approval.
3. **One stage at a time, one agent at a time.** Never run two stages or two implementers at once.
4. **Never edit a test to make it pass**, and never let a stage that does go through: "No test changed" is not optional.
5. **Never edit a standards doc** during a run, and never record a standards exception the developer didn't approve.
6. **Never loosen a stage's rules** (the 3-round limit, no new dependencies on its own, never touching the spec from a test stage). If a stage stops, show why.
7. **Don't commit, push, switch branches or create worktrees** except as Step 0 and stage 6 describe. Never push to the main branch.
8. **Keep the developer informed briefly.** After each stage, a few lines: what was done, what's next. The full reports are in the files and the progress note.
